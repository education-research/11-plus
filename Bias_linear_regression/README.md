# Bias: linear regression

This research builds on our [analysis into the effect sizes](https://github.com/education-research/11-plus/blob/main/Bias_effect_size/README.md) of different factors impacting 11-plus test scores. This compared the effect coaching, and candidates’ relative age and socio-economic status (SES) has on test scores. To calculate the impact on test scores experienced by children from lower socio-economic groups we used Free School Meal entitlement. This is useful starting point but it is a binary measure making it very unsuitable for correcting unfairness for individual children. Also, pupils missing FSM data are 357% more likely to have lived in care and “*missing data for this variable seems to be a marker of extreme disadvantage.*” (Gorard 2021). A further practical disadvantage in using this as the basis of a correction to scores is that Free School Meal eligibility is sensitive personal data.

Alternatively, Coombs ( 2017)recommended using the Income Deprivation Affecting Children Index (IDACI). This can be determined from applicants’ postcode which is not sensitive data and already captured when registering for the test. IDACI is also a continual variable so any adjustments are proportional to the degree of deprivation in the same way that age weighting works.

We obtained candidates’ test scores in both the 11-plus and the official Key Stage 2 Standard Assessment Tests taken in primary schools. The 11-plus scores consisted of Verbal and Non-Verbal Reasoning and Maths plus a Total weighted score (50% Verbal, and 25% for Non-Verbal and Maths). This is the score which determines whether they will be accepted for admissions to selective grammar schools in Buckinghamshire. The data spanned three separate years with a total (n=13,397) samples.

We applied five different models (linear regression, the log, square and square root of x, and an exponential model) to measure IDACI as a predictor of final scores. Results are in Table 1.

| **Formula** | **R2** | **Intercept** | **coefficient** | **pval Intercept** | **pval coefficient** |
| --- | --- | --- | --- | --- | --- |
| KS2_score ~ log(idaci) | 6.64% | 89.72 | -3.93 | 0 | 4.89E-202 |
| KS2_score ~ idaci | 6.94% | 104.65 | -45.21 | 0 | 2.27E-211 |
| log(KS2_score) ~ idaci | 6.81% | 4.64 | -0.49 | 0 | 1.67E-207 |
| KS2_score ~ sqrt(idaci) | 7.15% | 108.85 | -29.85 | 0 | 3.38E-218 |
| KS2_score ~ (idaci\**2) | 5.44% | 102.24 | -132.64 | 0 | 4.60E-165 |
| Verbal ~ log(idaci) | 8.66% | 87.10 | -4.93 | 0 | 9.19E-266 |
| Verbal ~ idaci | 8.87% | 105.78 | -56.17 | 0 | 1.34E-272 |
| log(Verbal) ~ idaci | 9.09% | 4.65 | -0.57 | 0 | 1.86E-279 |
| Verbal ~ sqrt(idaci) | 9.24% | 111.05 | -37.27 | 0 | 2.19E-284 |
| Verbal ~ (idaci\**2) | 6.83% | 102.76 | -163.15 | 0 | 6.11E-208 |
| Maths ~ log(idaci) | 7.04% | 88.37 | -4.44 | 0 | 1.44E-214 |
| Maths ~ idaci | 6.92% | 105.11 | -49.62 | 0 | 5.85E-211 |
| log(Maths) ~ idaci | 7.21% | 4.65 | -0.50 | 0 | 5.40E-220 |
| Maths ~ sqrt(idaci) | 7.33% | 109.84 | -33.18 | 0 | 1.30E-223 |
| Maths ~ (idaci\**2) | 5.32% | 102.44 | -144.00 | 0 | 3.52E-161 |
| NonVerbal ~ log(idaci) | 7.48% | 88.01 | -4.58 | 0 | 1.73E-228 |
| NonVerbal ~ idaci | 7.60% | 105.35 | -51.97 | 0 | 4.34E-232 |
| log(NonVerbal) ~ idaci | 7.76% | 4.65 | -0.54 | 0 | 3.80E-237 |
| NonVerbal ~ sqrt(idaci) | 7.95% | 110.26 | -34.57 | 0 | 2.38E-243 |
| NonVerbal ~ (idaci\**2) | 5.82% | 102.55 | -150.60 | 0 | 1.45E-176 |
| Total ~ log(idaci) | 9.47% | 87.65 | -4.72 | 0 | 1.01E-291 |
| Total ~ idaci | 9.59% | 105.51 | -53.48 | 0 | 1.36E-295 |
| log(Total) ~ idaci | 9.85% | 4.65 | -0.54 | 0 | 4.82E-304 |
| Total ~ sqrt(idaci) | 10.04% | 110.55 | -35.57 | 0 | 4.73e-310 |
| Total ~ (idaci\**2) | 7.37% | 102.63 | -155.22 | 0 | 6.88E-225 |

*Table 1: IDACI as a predictor of test scores (CEM 2016)*

When it came to predicting the each of the scores, the best explanatory factor came from taking the square root of IDACI. This accounted for (marginally) over 10% of candidates 11-plus final scores. Taking $\sqrt{IDACI}$ also reduced skew from 1.01 to 0.36 as shown in Figure 1.

![reducing skew in IDACI](output/buckinghamshire_idaci2sas_line154.png).

*Figure 1: reducing skew in IDACI*

![√IDACI as predictor of 11-plus test scores](output/buckinghamshire_idaci2sas.py_167_ALL.png).

*Figure 2:* $\sqrt{IDACI}$ *as predictor of 11-plus test scores.*

## The impact of correcting for SES on pass rates.

The data also included Free School Meal entitlement. This makes it possible to model the effect that controlling for SES would have on children from under-resourced backgrounds being admitted to selective schools. We assumed the test should qualify 25% of candidates and used this to empirically determine the pass rates for both. The results are in Table 2.

|  | index | Fail | Pass | Pass rate |
| --- | --- | --- | --- | --- |
| no SES correction | non-FSM | 9317 | 3306 | 26.19% |
|  | FSM | 730 | 44 | 5.68% |
| with SES correction | non-FSM | 9347 | 3276 | 25.95% |
|  | FSM | 700 | 74 | 9.56% |

*Table 2: The impact of controlling for SES on pass rates*

Prior to correction, the non-FSM pass rate was 26.2% and FSM 5.7%. When SES is controlled for, the non-FSM pass rate only drops by 0.2% to 26.0% but the proportion of FSM candidates passing increase from 5.7% to 9.6%. That’s 60% more FSM children passing. Figure 2 illustrates the relative distribution of scores with and without the adjustment.

*Figure 3:“before and after” adjusting scores for IDACI*

In addition to determining the coefficients Our research in to the [effect of candidates’ age](https://github.com/education-research/11-plus/tree/main/Bias_effect_size) also determined the R-square values as shown in Table 3.

| **Authority** | **Test** | **n=** | **Coefficients ‘days older’.** | **P>\|t\|** | **R2** | **Effect size** |
| --- | --- | --- | --- | --- | --- | --- |
| Kent | Maths | 16,386 | 0.000700251 | 1.82E-21 | 0.55% | 0.08473 |
|  | English |  | 0.00078643 | 1.14E-26 | 0.70% | 0.09516 |
|  | Reasoning |  | 0.00078589 | 1.23E-26 | 0.69% | 0.09509 |
| Lincolnshire | Verbal Reasoning | 4,267 | 0.000942611 | 6.12E-11 | 1.00% | 0.11406 |
|  | Non Verbal Reasoning |  | 0.000957252 | 3.33E-11 | 1.04% | 0.11583 |

*Table 3 regression results (Kent Council 2024; LCGS 2019)*

This varies between tests but the mean value taken across all five is only 0.8%. School entrance exam results have been adjusted for candidates’ relative age for over one hundred years although the adjustment is minimal. Socio-economic status explains more than ten times the final scores but this is not adjusted for.

## Bibliography

CEM. 2016. ‘Centre for Evaluation and Monitoring 11-plus Scores’.

Coombs, James. 2017. ‘Effects of Tutoring on the 11+’. *TRAK (Education blog)*. https://web.archive.org/web/20260215110711/https://trak.org.uk/negative-effects-of-tutoring-on-ks2-4-progress/ (February 15, 2026).

Gorard, Stephen. 2021. *How to Make Sense of Statistics*. London ; Thousand Oaks, CA: SAGE.

Kent Council. 2024. ‘Kent County Council, 11-plus Scores’. https://github.com/education-research.

LCGS. 2019. ‘Lincolnshire Consortium of Grammar Schools 2019 11-plus Scores’. https://github.com/education-research.
