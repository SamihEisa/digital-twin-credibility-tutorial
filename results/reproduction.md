# Reproduction results

Computed grades are in Excellent / Good / Fair / Poor order. Rows for C12 intermediate vectors use the source order described in the tutorial. Differences compare against the printed values before normalization. A dash indicates an unavailable comparison.


## Experiment 1. Conflicting sensors (Table 3)

| Calculation | Computed | Printed | Max absolute difference |
| --- | --- | --- | ---: |
| Dempster | 0.0000 / 1.0000 / 0.0000 / 0.0000 | 0.0000 / 1.0000 / 0.0000 / 0.0000 | 0.000000 |
| Murphy | 0.8158 / 0.1807 / 0.0010 / 0.0026 | 0.8158 / 0.1807 / 0.0010 / 0.0026 | 0.000047 |
| Yuan | 0.9449 / 0.0531 / 0.0008 / 0.0012 | 0.9447 / 0.0531 / 0.0008 / 0.0012 | 0.000221 |
| Xiao-style | 0.9556 / 0.0426 / 0.0009 / 0.0009 | 0.9555 / 0.0426 / 0.0009 / 0.0009 | 0.000105 |
| Proposed | 0.9616 / 0.0367 / 0.0008 / 0.0010 | 0.9631 / 0.0351 / 0.0008 / 0.0009 | 0.001579 |
| Proposed (pairs, singleton 1) | 0.9616 / 0.0367 / 0.0008 / 0.0010 | 0.9631 / 0.0351 / 0.0008 / 0.0009 | 0.001579 |
| Proposed (printed-divisor, singleton 1) | 0.9251 / 0.0726 / 0.0009 / 0.0013 | 0.9631 / 0.0351 / 0.0008 / 0.0009 | 0.037975 |

## Experiment 2. Sensor sufficiency (Table 5)

| Calculation | Computed | Printed | Max absolute difference |
| --- | --- | --- | ---: |
| Dempster | 0.0007 / 0.1951 / 0.8040 / 0.0003 | — | — |
| Murphy | 0.0013 / 0.2487 / 0.7497 / 0.0002 | — | — |
| Yuan with quality multiplier | 0.0051 / 0.6825 / 0.3123 / 0.0001 | 0.0039 / 0.5833 / 0.4129 / 0.0001 | 0.100582 |
| Xiao-style with quality multiplier | 0.0033 / 0.5942 / 0.4024 / 0.0001 | 0.0023 / 0.5084 / 0.4892 / 0.0001 | 0.086841 |
| Proposed | 0.0077 / 0.8575 / 0.1347 / 0.0001 | 0.0051 / 0.7670 / 0.2278 / 0.0000 | 0.093057 |
| Proposed with equal quality | 0.0012 / 0.3117 / 0.6869 / 0.0002 | — | — |
| Proposed (pairs, singleton 1) | 0.0082 / 0.8791 / 0.1126 / 0.0000 | 0.0051 / 0.7670 / 0.2278 / 0.0000 | 0.115187 |
| Proposed (printed-divisor, singleton 1) | 0.0078 / 0.8574 / 0.1347 / 0.0001 | 0.0051 / 0.7670 / 0.2278 / 0.0000 | 0.093107 |

## Experiment 3. Expert assessments (Table 7)

| Calculation | Computed | Printed | Max absolute difference |
| --- | --- | --- | ---: |
| Dempster | 0.0279 / 0.9721 / 0.0000 / 0.0000 | — | — |
| Murphy | 0.3072 / 0.6928 / 0.0000 / 0.0000 | — | — |
| Yuan with quality multiplier | 0.7290 / 0.2710 / 0.0000 / 0.0000 | 0.7306 / 0.2694 / 0.0000 / 0.0000 | 0.001615 |
| Xiao-style with quality multiplier | 0.6997 / 0.3003 / 0.0000 / 0.0000 | 0.6985 / 0.3015 / 0.0059 / 0.0000 | 0.005900 |
| Proposed | 0.9481 / 0.0519 / 0.0000 / 0.0000 | 0.8804 / 0.1196 / 0.0000 / 0.0000 | 0.067695 |
| Proposed with equal quality | 0.1625 / 0.8375 / 0.0000 / 0.0000 | — | — |
| Proposed (pairs, singleton 1) | 0.9581 / 0.0419 / 0.0000 / 0.0000 | 0.8804 / 0.1196 / 0.0000 / 0.0000 | 0.077656 |
| Proposed (printed-divisor, singleton 1) | 0.9628 / 0.0372 / 0.0000 / 0.0000 | 0.8804 / 0.1196 / 0.0000 / 0.0000 | 0.082428 |

## Experiment 4. Cloud replay (Tables 10–11)

| Calculation | Computed | Printed | Max absolute difference |
| --- | --- | --- | ---: |
| Expert 1 score 94 | 0.7875 / 0.2081 / 0.0003 / 0.0041 | 0.7871 / 0.2086 / 0.0003 / 0.0041 | 0.000530 |
| Expert 2 score 91 | 0.5924 / 0.3990 / 0.0012 / 0.0074 | 0.5923 / 0.3991 / 0.0012 / 0.0074 | 0.000119 |
| Expert 3 score 87 | 0.1880 / 0.7894 / 0.0071 / 0.0156 | 0.1884 / 0.7887 / 0.0072 / 0.0157 | 0.000669 |
| Expert 4 score 89 | 0.3869 / 0.5988 / 0.0031 / 0.0112 | 0.3873 / 0.5986 / 0.0030 / 0.0111 | 0.000379 |
| Expert 5 score 90 | 0.4945 / 0.4945 / 0.0019 / 0.0091 | 0.4943 / 0.4945 / 0.0020 / 0.0092 | 0.000176 |
| Bandwidth utilization from reported MSE | 0.9486 / 0.0441 / 0.0037 / 0.0037 | 0.9433 / 0.0491 / 0.0040 / 0.0036 | 0.005255 |

Selected Table 9 cloud parameters recalculated from Table 8.

| Indicator | Grade | Ex | En | He |
| --- | --- | ---: | ---: | ---: |
| C31 | Excellent | 150 | 42.46285 | 0.01 |
| C31 | Good | 75 | 21.23142 | 0.01 |
| C31 | Fair | 30 | 16.98514 | 0.01 |
| C31 | Poor | 5.5 | 3.82166 | 0.01 |
| C32 | Excellent | 0.5 | 0.42463 | 0.01 |
| C32 | Good | 1.5 | 0.42463 | 0.01 |
| C32 | Fair | 3.5 | 1.27389 | 0.01 |
| C32 | Poor | 7.5 | 2.12314 | 0.01 |
| C33 | Excellent | 25 | 21.23142 | 0.01 |
| C33 | Good | 75 | 21.23142 | 0.01 |
| C33 | Fair | 300 | 169.85138 | 0.01 |
| C33 | Poor | 750 | 212.31423 | 0.01 |
| C34 | Excellent | 95 | 4.24628 | 0.01 |
| C34 | Good | 85 | 4.24628 | 0.01 |
| C34 | Fair | 70 | 8.49257 | 0.01 |
| C34 | Poor | 30 | 25.47771 | 0.01 |

## Experiment 4. C12 intermediate audit

| Calculation | Computed | Printed | Max absolute difference |
| --- | --- | --- | ---: |
| Jousselme distances (upper triangle) | 0.1926 / 0.5895 / 0.3949 / 0.2894 / 0.3969 / 0.2023 / 0.0967 / 0.1946 / 0.3002 / 0.1056 | 0.1927 / 0.5896 / 0.3950 / 0.2894 / 0.3969 / 0.2023 / 0.0967 / 0.1946 / 0.3002 / 0.1056 | 0.000079 |
| Trust | 0.2563 / 0.2688 / 0.1596 / 0.1753 / 0.1401 | 0.2783 / 0.2824 / 0.1710 / 0.1833 / 0.0849 | 0.055237 |
| Information | 0.1643 / 0.2133 / 0.1797 / 0.2198 / 0.2230 | 0.1643 / 0.2133 / 0.1797 / 0.2198 / 0.2223 | 0.000690 |
| Adjusted information | 0.2547 / 0.2744 / 0.1866 / 0.1703 / 0.1141 | 0.2547 / 0.2744 / 0.1866 / 0.1703 / 0.1141 | 0.000042 |
| Weights | 0.3041 / 0.3436 / 0.1387 / 0.1391 / 0.0745 | 0.2334 / 0.3075 / 0.1568 / 0.2056 / 0.0967 | 0.070688 |
| Eq. 28 from printed trust and adjusted information | 0.3205 / 0.3503 / 0.1443 / 0.1411 / 0.0438 | 0.2334 / 0.3075 / 0.1568 / 0.2056 / 0.0967 | 0.087069 |
| WAE from proposed pipeline | 0.5597 / 0.4301 / 0.0021 / 0.0082 | 0.0089 / 0.0024 / 0.4660 / 0.5228 | 0.550763 |
| WAE from printed weights | 0.5228 / 0.4660 / 0.0024 / 0.0089 | 0.0089 / 0.0024 / 0.4660 / 0.5228 | 0.513934 |
| WAE from printed weights in reverse grade order | 0.0089 / 0.0024 / 0.4660 / 0.5228 | 0.0089 / 0.0024 / 0.4660 / 0.5228 | 0.000036 |
| C12 fused from proposed pipeline | 0.7887 / 0.2113 / 0.0000 / 0.0000 | 0.6406 / 0.3604 / 0.0000 / 0.0000 | 0.149067 |
| C12 fused from printed weights | 0.6400 / 0.3600 / 0.0000 / 0.0000 | 0.6406 / 0.3604 / 0.0000 / 0.0000 | 0.000598 |

## Experiment 4. Indicator hierarchy (Tables 13, 15 and 16)

| Calculation | Computed | Printed | Max absolute difference |
| --- | --- | --- | ---: |
| C22 from Table 11 | 0.9152 / 0.0848 / 0.0000 / 0.0000 | 0.9586 / 0.0409 / 0.0000 / 0.0000 | 0.043899 |
| C1 from printed child rows | 0.1641 / 0.8359 / 0.0000 / 0.0000 | 0.0340 / 0.9780 / 0.0000 / 0.0000 | 0.142133 |
| C2 from printed child rows | 0.9573 / 0.0427 / 0.0000 / 0.0000 | 0.9824 / 0.0152 / 0.0000 / 0.0000 | 0.027460 |
| C3 from printed child rows | 0.0000 / 0.0027 / 0.9970 / 0.0002 | 0.0000 / 0.0009 / 0.9987 / 0.0001 | 0.001842 |
| Overall from printed Table 15 rows | 0.9830 / 0.0170 / 0.0000 / 0.0000 | 0.8470 / 0.1691 / 0.0153 / 0.0000 | 0.152137 |
| Overall from printed Table 15 rows (singleton 0) | 0.9663 / 0.0332 / 0.0005 / 0.0000 | 0.8470 / 0.1691 / 0.0153 / 0.0000 | 0.135915 |
| Overall from printed Table 15 rows (singleton 1) | — | 0.8470 / 0.1691 / 0.0153 / 0.0000 | — |
| Overall from recomputed C1–C3 | 0.9669 / 0.0331 / 0.0000 / 0.0000 | 0.8470 / 0.1691 / 0.0153 / 0.0000 | 0.136036 |
| Overall from recomputed C1–C3 (singleton 0) | 0.9417 / 0.0581 / 0.0002 / 0.0000 | 0.8470 / 0.1691 / 0.0153 / 0.0000 | 0.111030 |
| Overall from recomputed C1–C3 (singleton 1) | — | 0.8470 / 0.1691 / 0.0153 / 0.0000 | — |
| Overall also propagating recomputed C12 and C22 | — | 0.8470 / 0.1691 / 0.0153 / 0.0000 | — |
| Overall also propagating recomputed C12 and C22 (singleton 0) | 0.9609 / 0.0391 / 0.0000 / 0.0000 | 0.8470 / 0.1691 / 0.0153 / 0.0000 | 0.129999 |
| Overall also propagating recomputed C12 and C22 (singleton 1) | — | 0.8470 / 0.1691 / 0.0153 / 0.0000 | — |
| Yuan with importance multiplier | 0.7630 / 0.2357 / 0.0013 / 0.0000 | 0.7846 / 0.2874 / 0.0020 / 0.0000 | 0.051670 |
| Xiao-style with importance multiplier | 0.8223 / 0.1656 / 0.0121 / 0.0000 | 0.8439 / 0.1978 / 0.0014 / 0.0000 | 0.032190 |

Runs that cannot form nonnegative evidence weights.

- Overall from printed Table 15 rows (singleton 1) yields signed Shapley values 0.1285 / 0.3801 / -0.0033.
- Overall from recomputed C1–C3 (singleton 1) yields signed Shapley values 0.1340 / 0.3850 / -0.0079.
- Overall also propagating recomputed C12 and C22 yields signed Shapley values 0.1934 / 0.3811 / -0.0417.
- Overall also propagating recomputed C12 and C22 (singleton 1) yields signed Shapley values 0.1836 / 0.4330 / -0.0836.

## Published mass totals that warrant inspection

| Row | Printed total |
| --- | ---: |
| Table 6 Expert 1 | 0.9700 |
| Table 7 Xiao | 1.0059 |
| Table 12 C12 | 1.0010 |
| Table 15 C1 | 1.0120 |
| Table 15 C2 | 0.9976 |
| Table 15 C3 | 0.9997 |
| Table 16 Yuan | 1.0740 |
| Table 16 Xiao | 1.0431 |
| Table 16 Proposed | 1.0314 |
