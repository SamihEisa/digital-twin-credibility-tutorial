# Data provenance and reproduction scope

The numerical fixtures come from Shi, Zhou, and Pan (2025). [DOI](https://doi.org/10.1016/j.simpat.2025.103152).

| Scope | Inputs | Comparison targets |
| --- | --- | --- |
| Experiment 1 | Table 2, uniform sufficiency assumed | Table 3 |
| Experiment 2 | Table 4 and Section 4.2 sufficiency | Table 5 |
| Experiment 3 | Table 6 and Section 4.3 expert weights | Table 7 |
| Experiment 4 | Sections 4.4 and Tables 8, 10–15, including the reported bandwidth MSE and indicator importance | Tables 9–16 and the worked C12 trace |

All four-grade rows follow **Excellent, Good, Fair, Poor**. The C12 trace fields for trust, information, adjusted information and weights follow Expert 1 through Expert 5. The C12 trace field for the weighted average uses its printed order. Computed inputs are normalized row by row to satisfy the BPA constraint. Printed targets retain their original numerical values. Table 5's Yuan Excellent cell is rendered as “00039” in the paper and is read as 0.0039.

- Table 6 Expert 1 sums to 0.9700. The calculation proportionally normalizes the observed entries and makes no assumption about the missing 0.0300.
- Table 9 has a visibly displaced C31 Good group and lists C32 Good entropy as 0.4546. The code derives parameters from Table 8 and Eq. 9. C32 Good entropy is 1/2.355 ≈ 0.42463.
- Applying Eqs. 27–28 to the printed C12 trust and adjusted information gives a different weight vector from the printed weights. Applying Eq. 29 to the printed weights recovers the printed average in reverse grade order. Five copies of that average give a C12 result within 0.0006 of the displayed Table 12 result. The printed C12 output sums to 1.0010.
- Table 15 contains non-unit mass totals, including C1 at 1.0120. The proposed row in Table 16 sums to 1.0314. The Yuan and Xiao rows in Table 16 sum to 1.0740 and 1.0431 respectively. See the generated comparison for the exact values used.
- Section 4.4 provides the three AHP importance weights (0.29, 0.54, 0.16). Fusion uses their relative proportions. The judgments behind the AHP matrix are unavailable in the paper.
- The data availability statement says that the underlying data are available on request. The paper does not disclose the raw paired streams, several upstream indicator values, or the random draws that produced the displayed cloud BPAs. The deterministic cloud replay sets sampled entropy to its mean. A seeded example demonstrates stochastic sampling.
- The paper does not fully specify the coalition baseline, singleton treatment or resolution of negative Shapley contributions. The tutorial gives the assumptions and computes sensitivity to the choices it exposes. The cited Yuan algorithm is runnable, including a disclosed quality multiplier for Experiments 2–4 where Shi et al. do not specify how the comparator used the weights. The Xiao-style comparator uses the reported Jensen–Shannon divergence over focal masses, inverse mean divergence support, and exponential Deng information volume. The inverse support and quality handling are explicit reconstruction choices. [Xiao (2019)](https://doi.org/10.1016/j.inffus.2018.04.003) · [Song and Deng (2019), Eq. 9](https://doi.org/10.1177/1550147719841295)

The fixtures include the numerical values needed to audit the experiments. The publisher PDF, raw measurements, and paper figures are external to this repository.
