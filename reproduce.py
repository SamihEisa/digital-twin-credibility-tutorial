"""Generate comparison tables from the published inputs."""

import argparse
import json
from itertools import combinations
from math import fsum
from pathlib import Path

from credibility.cloud import cloud_mass, parameters
from credibility.evidence import (
    GRADES, NegativeTrustError, combine, improved, murphy, normalize, singleton_mass, sufficiency,
    vector, weighted_average, xiao_style, yuan,
)

ROOT = Path(__file__).resolve().parent


def load_data():
    return json.loads((ROOT / "data" / "shi2025.json").read_text(encoding="utf-8"))


def masses(rows):
    return [singleton_mass(row) for row in rows.values()]


def fmt(values, digits=4):
    return " / ".join(f"{value:.{digits}f}" for value in values)


def comparison(lines, label, calculated, printed=None):
    computed = fmt(calculated) if calculated is not None else "—"
    reported = fmt(printed) if printed is not None else "—"
    gap = "—"
    if calculated is not None and printed is not None:
        gap = f"{max(abs(a - b) for a, b in zip(calculated, printed, strict=True)):.6f}"
    lines.append(f"| {label} | {computed} | {reported} | {gap} |")


def heading(lines, title):
    lines.extend(["", f"## {title}", "",
                  "| Calculation | Computed | Printed | Max absolute difference |",
                  "| --- | --- | --- | ---: |"])


def sensor_and_expert_cases(lines, data):
    for index, title in enumerate(("Conflicting sensors", "Sensor sufficiency", "Expert assessments"), 1):
        case = data[f"experiment_{index}"]
        evidence = masses(case["inputs"])
        quality = case.get("sufficiency")
        if "relative_quality" in case:
            quality = sufficiency(case["relative_quality"])
        published = case["published"]
        heading(lines, f"Experiment {index}. {title} (Table {case['output_table']})")
        for label, method in (("Dempster", combine), ("Murphy", murphy)):
            comparison(lines, label, vector(method(evidence)), published.get(label))
        comparison(lines, "Yuan" if quality is None else "Yuan with quality multiplier",
                   vector(yuan(evidence, quality)), published["Yuan"])
        comparison(lines, "Xiao-style" if quality is None else "Xiao-style with quality multiplier",
                   vector(xiao_style(evidence, quality)), published["Xiao"])
        comparison(lines, "Proposed", vector(improved(evidence, quality).fused), published["Proposed"])
        if quality is not None:
            comparison(lines, "Proposed with equal quality", vector(improved(evidence).fused))
        for mode, singleton in (("pairs", 1.0), ("printed-divisor", 1.0)):
            variant = improved(evidence, quality, similarity=mode, singleton=singleton)
            comparison(lines, f"Proposed ({mode}, singleton {singleton:g})",
                       vector(variant.fused), published["Proposed"])


def cloud_cases(lines, case):
    heading(lines, "Experiment 4. Cloud replay (Tables 10–11)")
    for i, score in enumerate(case["C12_scores"], 1):
        label = f"Expert {i}"
        row = vector(cloud_mass(score, case["cloud_intervals"]["C12"]))
        comparison(lines, f"{label} score {score}", row, case["C12_experts_table_10"][label])
    bandwidth = vector(cloud_mass(case["bandwidth_mse"], case["cloud_intervals"]["C22.1"]))
    comparison(lines, "Bandwidth utilization from reported MSE", bandwidth,
               case["C22_metrics_table_11"]["Bandwidth utilization"])
    lines.extend(["", "Selected Table 9 cloud parameters recalculated from Table 8.", "",
                  "| Indicator | Grade | Ex | En | He |", "| --- | --- | ---: | ---: | ---: |"])
    for indicator in ("C31", "C32", "C33", "C34"):
        for grade, (center, entropy, hyper) in zip(GRADES, parameters(case["cloud_intervals"][indicator])):
            lines.append(f"| {indicator} | {grade} | {center:g} | {entropy:.5f} | {hyper:g} |")


def c12_case(lines, case):
    heading(lines, "Experiment 4. C12 intermediate audit")
    evidence = masses(case["C12_experts_table_10"])
    printed = case["C12_trace"]
    trace = improved(evidence, case["C12_sufficiency"])
    pairs = list(combinations(range(len(evidence)), 2))
    comparison(lines, "Jousselme distances (upper triangle)",
               [trace.distances[i][j] for i, j in pairs],
               [printed["distances"][i][j] for i, j in pairs])
    for key in ("trust", "information", "adjusted_information", "weights"):
        comparison(lines, key.replace("_", " ").capitalize(), getattr(trace, key), printed[key])
    product_weights = normalize(a * b for a, b in zip(printed["trust"], printed["adjusted_information"]))
    comparison(lines, "Eq. 28 from printed trust and adjusted information", product_weights, printed["weights"])
    from_printed_weights = weighted_average(evidence, printed["weights"])
    comparison(lines, "WAE from proposed pipeline", vector(trace.average), printed["average"])
    comparison(lines, "WAE from printed weights", vector(from_printed_weights), printed["average"])
    comparison(lines, "WAE from printed weights in reverse grade order",
               vector(from_printed_weights)[::-1], printed["average"])
    target = case["subindicators_tables_12_to_14"]["C1"]["C12"]
    comparison(lines, "C12 fused from proposed pipeline", vector(trace.fused), target)
    comparison(lines, "C12 fused from printed weights",
               vector(combine([from_printed_weights] * len(evidence))), target)
    return trace.fused


def network_case(lines, case, c12):
    heading(lines, "Experiment 4. Indicator hierarchy (Tables 13, 15 and 16)")
    groups = case["subindicators_tables_12_to_14"]
    parents = case["indicators_table_15"]
    published = case["published_table_16"]
    importance = case["indicator_importance"]
    c22 = improved(masses(case["C22_metrics_table_11"])).fused
    comparison(lines, "C22 from Table 11", vector(c22), groups["C2"]["C22"])

    replayed, propagated = [], []
    replacements = {"C12": c12, "C22": c22}
    for group, rows in groups.items():
        result = improved(masses(rows)).fused
        replayed.append(result)
        comparison(lines, f"{group} from printed child rows", vector(result), parents[group])
        child_masses = [replacements[child] if child in replacements else singleton_mass(row)
                        for child, row in rows.items()]
        propagated.append(improved(child_masses).fused)
    failures = []
    scenarios = {
        "Overall from printed Table 15 rows": masses(parents),
        "Overall from recomputed C1–C3": replayed,
        "Overall also propagating recomputed C12 and C22": propagated,
    }
    for label, inputs in scenarios.items():
        for singleton in (0.55, 0.0, 1.0):
            variant = label if singleton == 0.55 else f"{label} (singleton {singleton:g})"
            try:
                output = vector(improved(inputs, importance, singleton=singleton).fused)
            except NegativeTrustError as exc:
                output = None
                failures.append(f"- {variant} yields signed Shapley values {fmt(exc.shapley)}.")
            comparison(lines, variant, output, published["Proposed"])
    comparison(lines, "Yuan with importance multiplier",
               vector(yuan(masses(parents), importance)), published["Yuan"])
    comparison(lines, "Xiao-style with importance multiplier",
               vector(xiao_style(masses(parents), importance)), published["Xiao"])
    if failures:
        lines.extend(["", "Runs that cannot form nonnegative evidence weights.", "", *failures])
    return published


def generate_report():
    data = load_data()
    lines = ["# Reproduction results", "",
             "Computed grades are in Excellent / Good / Fair / Poor order. Rows for C12 "
             "intermediate vectors use the source order described in the tutorial. "
             "Differences compare against the printed values before normalization. "
             "A dash indicates an unavailable comparison.", ""]
    sensor_and_expert_cases(lines, data)
    case = data["experiment_4"]
    cloud_cases(lines, case)
    c12 = c12_case(lines, case)
    published = network_case(lines, case, c12)
    lines.extend(["", "## Published mass totals that warrant inspection", "",
                  "| Row | Printed total |", "| --- | ---: |"])
    examples = {
        "Table 6 Expert 1": data["experiment_3"]["inputs"]["Expert 1"],
        "Table 7 Xiao": data["experiment_3"]["published"]["Xiao"],
        "Table 12 C12": case["subindicators_tables_12_to_14"]["C1"]["C12"],
        **{f"Table 15 {key}": row for key, row in case["indicators_table_15"].items()},
        **{f"Table 16 {key}": row for key, row in published.items()},
    }
    for name, row in examples.items():
        lines.append(f"| {name} | {fsum(row):.4f} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the Markdown report to this path")
    args = parser.parse_args()
    report = generate_report()
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        print(report, end="")


if __name__ == "__main__":
    main()
