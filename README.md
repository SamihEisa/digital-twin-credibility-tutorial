# Digital twin credibility with evidence theory

A step-by-step Python tutorial and numerical reproduction of Shi, Zhou, and Pan (2025), *A credibility evaluation method for digital twin based on improved evidence theory*. [Read the paper](https://doi.org/10.1016/j.simpat.2025.103152).

## Start here

1. Open [tutorial.ipynb](tutorial.ipynb) in Jupyter and run the cells in order. The notebook starts with set-valued evidence and ends with the paper's network case. The Markdown version is available in [TUTORIAL.md](TUTORIAL.md).
2. Run the reproduction and checks from the repository root with Python 3.10 or later. The scripts use the Python standard library. Jupyter is optional.

```bash
python reproduce.py
python -m unittest discover -s tests -v
```

To write the comparison tables to a file, run `python reproduce.py --output results/reproduction.md`.

## Results at a glance

| Case | What the tutorial recovers | Computed leading mass vs. printed |
| --- | --- | --- |
| 1. Conflicting sensors | Dempster gives Good. Murphy and the improved method give Excellent | Improved Excellent 0.9616 vs. 0.9631 |
| 2. Sensor sufficiency | Equal sufficiency gives Fair. Reported sufficiency shifts the result to Good | Improved Good 0.8575 vs. 0.7670 |
| 3. Expert assessments | The reported sufficiency shifts the leading grade to Excellent | Improved Excellent 0.9481 vs. 0.8804 |
| 4. Network credibility | Using the published C12 weights yields 0.6400 for Excellent. Using the published top-level indicators yields Excellent | Overall Excellent 0.9830 vs. 0.8470 |

The [full results](results/reproduction.md) compare each grade and key intermediate values. The reported network output in Table 16 sums to 1.0314, so it cannot be matched exactly by a normalized BPA. Several other printed rows also have inconsistent totals. The [data notes](data/README.md) identify these cases, the uncertain implementation choices, and the inputs available from the publication. The reproduction uses the published BPAs for Experiments 1–3 and resumes Experiment 4 from the published checkpoints when raw inputs are unavailable.

## Files

| Path | Purpose |
| --- | --- |
| [tutorial.ipynb](tutorial.ipynb) | Executable lessons, exercises and answer checks |
| [TUTORIAL.md](TUTORIAL.md) | The same lessons in Markdown |
| [credibility/evidence.py](credibility/evidence.py) | Dempster–Shafer primitives, baselines, and the improved fusion pipeline |
| [credibility/cloud.py](credibility/cloud.py) | Cloud model and MSE functions |
| [data/shi2025.json](data/shi2025.json) | Published numerical inputs and targets in the paper’s grade order |
| [reproduce.py](reproduce.py) | All four experiments and the C12 trace audit |
| [results/reproduction.md](results/reproduction.md) | Generated comparison tables |
| [tests/test_reproduction.py](tests/test_reproduction.py) | Mathematical and reproduction checks |

## Citation

Jianfeng Shi, Qian Zhou, and Chengsheng Pan. 2025. *A credibility evaluation method for digital twin based on improved evidence theory*. Simulation Modelling Practice and Theory 143, 103152. [DOI](https://doi.org/10.1016/j.simpat.2025.103152).
