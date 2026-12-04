# Digital twin credibility from first principles

Work in the repository root. Read each section, predict the output, then run its Python block. The state carries forward between sections in the notebook. The examples build toward Sections 2–4 of Shi, Zhou, and Pan (2025). [Paper](https://doi.org/10.1016/j.simpat.2025.103152).

### 1. Represent evidence as mass on sets

The frame of discernment is the set of possible credibility grades. A **basic probability assignment** (BPA) distributes one unit of mass across nonempty subsets of the frame. A focal set is a subset with positive mass. If a source assigns 0.2 to {Excellent, Good}, it supports that unresolved pair. The mass contributes to the plausibility of either grade and to the belief of the pair.

For a proposition A, belief adds masses whose focal sets are contained in A. Plausibility adds masses whose focal sets intersect A. In the example, the strict support for Excellent is 0.6, and the support compatible with Excellent is 0.8.

```python
from math import fsum, isclose

from credibility.cloud import cloud_mass, mean_squared_error, parameters
from credibility.evidence import (
    GRADES, belief, combine, dempster, deng_entropy, distance, improved,
    murphy, normalize, plausibility, singleton_mass, sufficiency, vector,
    weighted_average, yuan,
)
from reproduce import fmt, load_data, masses

data = load_data()
excellent = frozenset({"Excellent"})
good = frozenset({"Good"})
either = excellent | good
source = {excellent: 0.6, good: 0.2, either: 0.2}
assert isclose(belief(source, excellent), 0.6)
assert isclose(plausibility(source, excellent), 0.8)
print("Belief and plausibility of Excellent:", belief(source, excellent),
      plausibility(source, excellent))
```

**Exercise.** Compute belief and plausibility for Good by hand. Check your answer with the two functions. In the four paper cases, all provided grade BPAs have singleton support, so belief and plausibility coincide for each grade.

### 2. Combine independent BPAs and diagnose conflict

In Eqs. 3–4, multiply each pair of focal masses and assign its product to the set intersection. The products assigned to the empty set sum to conflict K. Divide every surviving product sum by 1 − K. If K is 1 the operation is undefined. With singleton grades, the algorithm reduces to multiplying the two vectors component by component and normalizing the products.

Apply this to Experiment 1. Four sensors favor Excellent, yet Sensor 2 assigns Excellent zero mass. Direct combination makes the product for Excellent zero. Good is the only grade with a positive product across all five inputs. The result is a unit mass on Good.

```python
case1 = data["experiment_1"]
inputs1 = masses(case1["inputs"])
_, k12 = dempster(inputs1[0], inputs1[1])
print("Conflict for sensors 1 and 2:", round(k12, 4))
print("Dempster:", fmt(vector(combine(inputs1))))
print("Murphy:", fmt(vector(murphy(inputs1))))
assert vector(combine(inputs1)) == (0.0, 1.0, 0.0, 0.0)
```

Murphy's rule takes the arithmetic average first and fuses five copies of that average. It gives each source equal weight in the average and retains support for Excellent. The rest of the tutorial replaces those equal weights with evidence-dependent weights.

**Exercise.** Change Sensor 2’s Excellent mass from zero to 0.01 and normalize its row with `singleton_mass`. Does the product for Excellent recover immediately? Does Excellent also become the leading grade?

### 3. Map scores and sensor errors to the same grades

Eq. 9 sets the center Ex to the interval midpoint, the spread En to interval width divided by 2.355, and hyper-entropy He to 0.01. Eq. 10 evaluates Gaussian membership at a score or error using a spread sampled from a normal distribution with mean En and standard deviation He. Normalize the four memberships across grades to form the BPA for **one** observation. The calculation below uses the mean spread for the reproducible baseline and a seeded sample to illustrate the stochastic formulation.

```python
network = data["experiment_4"]
intervals = network["cloud_intervals"]["C12"]
score = network["C12_scores"][0]
print("C12 parameters by grade:", parameters(intervals))
print("Score 94, mean spread:", fmt(vector(cloud_mass(score, intervals))))
print("Score 94, seed 42:", fmt(vector(cloud_mass(score, intervals, seed=42))))
print("Score 94, Table 10:", fmt(network["C12_experts_table_10"]["Expert 1"]))

bandwidth = cloud_mass(network["bandwidth_mse"], network["cloud_intervals"]["C22.1"])
print("Bandwidth from reported MSE:", fmt(vector(bandwidth)))

example_mse = mean_squared_error([1.0, 2.0, 3.0], [1.1, 1.9, 3.2])
assert isclose(example_mse, 0.02)
```

The C12 scores rate parameter rationality, so larger scores receive better grades. For bandwidth utilization the measured quantity is an error, so smaller values receive better grades. The MSE in the final two lines uses invented paired observations to show how the function works. The paper’s reference and simulated bandwidth samples would be needed to recalculate its reported MSE from scratch.

### 4. Measure disagreement and uncertainty

The **Jousselme distance** in Eqs. 5–6 compares two BPAs with a matrix whose entries are the Jaccard similarity between focal sets. When all focal sets are singletons this simplifies to Euclidean distance divided by √2. Eq. 18 defines evidence similarity as 1 minus this distance. Dempster's conflict K measures the mass of disjoint intersections. For example, two identical dispersed BPAs can have positive K and zero Jousselme distance.

**Deng entropy** in Eq. 7 is −Σ m(A) log₂[m(A)/(2^|A|−1)]. It includes a term for the number of hypotheses in a focal set and reduces to Shannon entropy for singleton masses. Shi et al. use exp(entropy) as the information volume. Base 2 is the implemented convention and closely recovers the printed C12 adjusted volumes. A larger entropy can increase this particular weighting factor while other factors can reduce the total weight.

```python
print("Distances from Sensor 2:", fmt([distance(inputs1[1], item) for item in inputs1]))
assert distance(inputs1[1], inputs1[1]) == 0
_, same_sensor_conflict = dempster(inputs1[1], inputs1[1])
assert same_sensor_conflict > 0

assert isclose(distance({excellent: 1.0}, {either: 1.0}), 0.5**0.5)
print("Deng entropy of resolved grade:", deng_entropy({excellent: 1.0}))
print("Deng entropy of unresolved pair:", deng_entropy({either: 1.0}))
```

### 5. Weight agreement, evidence quality and indicator importance

**Sufficiency** represents the quality of an evidence source. Section 3.3.1 combines five quality dimensions with equal weights and divides each raw score by the largest score in the group. When building scores yourself, orient the inputs consistently before aggregation. Larger precision and stability should increase the score, while a larger raw error rate should reduce it. **Importance** describes how much an indicator matters to the assessment. The network experiment uses equal within-group importance and reported AHP weights for the three top-level indicators.

The cooperative game assigns a value to each coalition of sources. The implementation uses the following conventions for details the paper leaves open.

| Step | Calculation |
| --- | --- |
| Coalition similarity | Mean over distinct unordered pairs. Use 0.55 for a singleton, giving it zero gain. |
| Gain | Logistic transform with slope 10 and midpoint 0.55, minus 0.5. |
| Coalition baseline | Sum the members' relative sufficiency or importance. The empty coalition has value zero. |
| Coalition value | Multiply the baseline by 1 + gain. |
| Trust | Compute exact Shapley contributions under Eq. 11 and divide by their sum. |
| Adjusted information | Multiply the information volume by the quality factor, then normalize. |
| Final weights | Multiply the trust and adjusted information element by element, then normalize. |

Eq. 20 also admits a reading in which the sum of ordered off-diagonal similarities is divided by the coalition size. This can produce values greater than 1. The script runs that interpretation as a sensitivity check. Some settings give negative Shapley contributions. A negative Shapley value is valid as a game attribution, but it cannot be used directly as a BPA weight. The implementation reports such settings as undefined for fusion.

```python
from math import exp

case2 = data["experiment_2"]
inputs2 = masses(case2["inputs"])
relative_quality = case2["sufficiency"]
trace = improved(inputs2, relative_quality)

# For Sensors 1 and 2, use the mask 011 in binary.
s12 = trace.similarities[0][1]
gain = 1 / (1 + exp(-10 * (s12 - 0.55))) - 0.5
baseline = sum(normalize(relative_quality)[:2])
assert isclose(trace.coalitions[0b011], baseline * (1 + gain))
assert isclose(fsum(trace.shapley), trace.coalitions[0b111])
for label in ("shapley", "trust", "entropy", "adjusted_information", "weights"):
    print(label, fmt(getattr(trace, label)))
```

For three sources, the Shapley contribution of Sensor 1 comprises the gain from adding it to the empty coalition (weight 1/3), adding it to each of Sensors 2 and 3 alone (1/6 each), and adding it to {2,3} (1/3). The formula averages its marginal contribution over every possible ordering. Exact enumeration grows exponentially with the number of sources and is capped at 12 in this tutorial.

**Exercise.** Look at Eq. 25 and the coalition baseline. Predict what happens to Sensor 2’s total weight if its sufficiency drops from 1.0 to 0.5. Change the vector and rerun the previous cell.

### 6. Fuse the weighted average and compare Experiments 1–3

Eq. 29 takes the weighted average BPA. For n sources, start with one copy of this average and apply Dempster's rule n − 1 times with a fresh identical copy at each step. For singleton grades, this is equivalent to raising each average component to power n followed by normalization. The sharpening can amplify small weight differences. The output expresses belief mass under this fusion procedure. Calibration against independent outcomes would require a separate evaluation.

```python
expected = normalize(x ** len(inputs2) for x in vector(trace.average))
assert all(isclose(a, b) for a, b in zip(vector(trace.fused), expected))
print("Experiment 1, proposed:", fmt(vector(improved(inputs1).fused)))
print("Experiment 1, Yuan:", fmt(vector(yuan(inputs1))))
print("Experiment 2, equal source sufficiency:", fmt(vector(improved(inputs2).fused)))
print("Experiment 2, reported sufficiency:", fmt(vector(trace.fused)))

case3 = data["experiment_3"]
inputs3 = masses(case3["inputs"])
quality3 = sufficiency(case3["relative_quality"])
print("Experiment 3, reported expert sufficiency:", fmt(vector(improved(inputs3, quality3).fused)))
print("Experiment 3, published proposed result:", fmt(case3["published"]["Proposed"]))
```

Experiment 1 recovers the leading grade and approximately the proposed mass. In Experiment 2 the leading grade changes from Fair to Good when the reported sufficiency is applied. Experiment 3 recovers Excellent with the expert weights. Compare the full vectors in [results/reproduction.md](results/reproduction.md). The Yuan baseline uses Jousselme support and information volume. Its optional quality multiplier is documented in [data/README.md](data/README.md). [Yuan et al.](https://doi.org/10.1186/s40064-016-2205-6)

### 7. Audit the network case from C12 to overall credibility

First use Table 10 as the common starting point for the published and computed C12 traces. Recalculate the distances and adjusted information, then check whether the printed vectors satisfy the equations directly.

```python
c12_inputs = masses(network["C12_experts_table_10"])
c12 = improved(c12_inputs, network["C12_sufficiency"])
published_c12 = network["C12_trace"]
print("Distance between experts 1 and 2:", round(c12.distances[0][1], 4))
print("Adjusted information recomputed:", fmt(c12.adjusted_information))
product_weights = normalize(a * b for a, b in zip(published_c12["trust"],
                                                published_c12["adjusted_information"]))
print("Weights from printed trust and adjusted information:", fmt(product_weights))
print("Printed weights:", fmt(published_c12["weights"]))

average = weighted_average(c12_inputs, published_c12["weights"])
print("Average using printed weights:", fmt(vector(average)))
print("Average in reverse grade order:", fmt(vector(average)[::-1]))
print("Average as printed:", fmt(published_c12["average"]))
print("C12 fused using printed weights:", fmt(vector(combine([average] * len(c12_inputs)))))
```

Next, assess overall credibility from the three primary groups: design C1, operation C2, and interaction C3. Use their printed BPAs from Table 15 as checkpoints and the paper’s reported indicator importance. This isolates the final step from upstream uncertainty. Then recompute C1–C3 from the published sub-indicators and try the final fusion again. The full script also tries carrying the recomputed C12 and C22 forward.

```python
importance = network["indicator_importance"]
from_printed = improved(masses(network["indicators_table_15"]), importance)
recalculated_groups = [
    improved(masses(rows)).fused
    for rows in network["subindicators_tables_12_to_14"].values()
]
from_computed = improved(recalculated_groups, importance)
printed_overall = network["published_table_16"]["Proposed"]
print("Overall from printed group rows:", fmt(vector(from_printed.fused)))
print("Overall from recomputed groups:", fmt(vector(from_computed.fused)))
print("Overall as printed:", fmt(printed_overall), "row sum:", fsum(printed_overall))
```

**Exercise.** Rerun the top-level fusion with three equal importance weights. Compare the leading mass with the reported weighting. Then vary the singleton convention between 0 and 1 and inspect when signed trust prevents fusion. See [data/README.md](data/README.md) for what would be needed to repeat the experiment from raw data.

### Exercise answers

- Good has belief 0.2 and plausibility 0.4 in the first example.
- Giving Sensor 2 an Excellent mass of 0.01 makes the product positive. Good still leads.
- Reducing Sensor 2’s sufficiency to 0.5 reduces its final weight. Run the snippet below to see by how much.
- Equal top-level importance changes the network assessment because the highly Excellent operation group loses some influence. Compare the full grade vector and the top-level weights. A singleton similarity of 1 can yield negative Shapley trust with the reported importance.

```python
lower_quality = [relative_quality[0], 0.5, relative_quality[2]]
lower_trace = improved(inputs2, lower_quality)
assert lower_trace.weights[1] < trace.weights[1]
print("Sensor 2 weight before and after:", fmt([trace.weights[1], lower_trace.weights[1]]))

equal_importance = improved(masses(network["indicators_table_15"]))
print("Equal-importance network grades:", fmt(vector(equal_importance.fused)))
print("Indicator weights, stated importance:", fmt(from_printed.weights))
print("Indicator weights, equal importance:", fmt(equal_importance.weights))
```
