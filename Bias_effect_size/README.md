# Bias: effect size

Our research objective was to compare the effect each of three factors has on the outcome of the “11-plus” selection tests used by some English grammar schools.

1. Coaching
2. Candidates’ relative age within their year group
3. Socio-economic status.

We calculated effect sizes to compare each of these. Effect size is a simple but very powerful method to measure the effectiveness of an intervention by comparing a control group $`{\overline{x}}_{2}`$ 
against another group $`{\overline{x}}_{1}`$ which has undergone some intervention (Cohen 2013):

$$
d=\frac{{\overline{x}}_{1}-{\overline{x}}_{2}}{s}
$$

This is then divided by standard deviation across both groups. This makes it possible to directly compare the effect each has on the outcome. We can then answer questions such as whether coaching has a greater or lesser effect than socio-economic status.

## Coaching

Numerous studies have found that coaching, which involves practicing similar material as the real test, familiarisation with the testing procedure itself, and teaching strategies aimed at optimising high scores are very effective (Becker 1990; Bunting and Mooney 2001; Egan and Bunting 1991; Wigdor 1982). We are not aware of any which expressed the results as an effect size and used Egan and Bunting’s results as this was specifically based on the 11-plus.

The control group (n=184, μ=23.94, σ=11.82) had no coaching. The experimental group (n=189, μ=60.53, σ=15.98) were intensely tutored for a year resulting in differences of 30 – 40 points difference. We first determined the standard deviation across both groups:

$$
s=\frac{\left(n_{1}\times s_{1}\right)+(n_{2}\times s_{1})}{n_{1}+n_{2}}=13.93
$$ 

Putting these values into Cohen’s equation we get

$$
d=\frac{60.53-23.94}{13.93}\mathrm{=2.63\sigma }
$$

(Note the numerator here is the “30-40 points difference” observed in the paper. The denominator converts this to standard deviations so it can be compared with other interventions.) This puts the mean score for coached children at the 99.6th percentile compared to uncoached candidates.

## Age bias

Obtaining any data relating to the English 11-plus is very difficult but with persistence, we were able to obtain raw test scores linked to candidates’ dates of birth from two large scale tests taken in Kent and Lincolnshire covering over twenty thousand candidates.

| **Authority** | **Test** | **n=** | **Coefficients ‘days older’.** | **P>\|t\|** | **R2** | **Effect size** |
| --- | --- | --- | --- | --- | --- | --- |
| Kent | Maths | 16,386 | 0.000700251 | 1.82E-21 | 0.55% | 0.08473 |
|  | English |  | 0.00078643 | 1.14E-26 | 0.70% | 0.09516 |
|  | Reasoning |  | 0.00078589 | 1.23E-26 | 0.69% | 0.09509 |
| Lincolnshire | Verbal Reasoning | 4,267 | 0.000942611 | 6.12E-11 | 1.00% | 0.11406 |
|  | Non Verbal Reasoning |  | 0.000957252 | 3.33E-11 | 1.04% | 0.11583 |

*Table 1 regression results (citation needed!!)*

Raw scores (μ=0, σ=1) were normalised then linear regression used to determine the coefficient of age on the observed scores. (See the script lincs_kent_regression.py). Effect size is a comparison between two distinct groups but candidates’ ages are a continuous variable. To determine the average difference that age makes we multiplied the daily coefficient by 121 days (1/3 of a year.) This is the mean difference in age between all pairs of children in a given year group.

The lowest effect size observed is for Maths. This is unsurprising as this is normally only taught when children start formal education. The 11-plus is unregulated so there is no consistency on what subjects are tested but the mean effect size we get across all five papers is 0.1σ. This is broadly consistent with different types of tests taken by children in their final year at primary school (Crawford, Dearden, and Meghir 2007).

## Socio-economic bias (358 words)

Finding suitable data here was also challenging but in 2017 Buckinghamshire’s grammar schools announced they were switching their test provider from the Centre for Evaluation and monitoring (CEM) back to Granada Learning Assessment (GLA). This was despite the fact the grammars had complained five years earlier that GLA's test favoured pupils from more advantaged backgrounds (Reidy 2014).

This U-turn prompted the council to link Free School Meal (FSM) eligibility to the test results. By default, all Buckinghamshire primary school children are enrolled in the test so, “*The element of self-selection is therefore largely removed.*” (Johnes 2016, page 4). After removing candidates living outside the county, we obtained final scores of over five thousand auto-enrolled candidates along with FSM eligibility for both years as summarised in Table 2.

|  |  |  |  |
| --- | --- | --- | --- |
|  |  | **2017 (CEM)** | **2018 GLA)** |
| **Full test cohort** | **n=** | 5420 | 5786 |
|  | **mean** | 90.66 | 105.44 |
|  | **std deviation** | 36.14 | 19.56 |
|  | **pass rate** | 26.16% | 26.60% |
| **% of FSM6 eligible in full cohort** |  | 12.69% | 12.74% |
| **FSM6 == False** | **n=** | 4732 | 5049 |
|  | **mean** | 94.70 | 107.69 |
|  | **std deviation** | 35.24 | 19.13 |
|  | **pass rate** | 29.16% | 29.91% |
| **FSM6 == True** | **n=** | 688 | 737 |
|  | **mean** | 62.93 | 89.97 |
|  | **std deviation** | 29.43 | 14.95 |
|  | **pass rate** | 5.52% | 3.93% |
| **effect sizes** | **Cohen’ Delta** | -0.879 | -0.906 |
|  | **Glass’s Delta** | -0.901 | -0.927 |

*Table 2: Buckinghamshire 11-plus test figures (derived from BCC 2018)*

In 2017 the effect size for FSM eligibility was *minus* 0.879σ resulting in a 5.52% pass rate. The following year the FSM effect size was *minus* 0.906σ and the pass rate only 3.93% compared to the 29.91% pass rate of their peers. The council’s concerns over whether a change of test provider had increased or decreased prejudice towards children from poorly resourced backgrounds misses the point. Both are bad.

Figure 1 shows the normalised distributions of those in receipt of Free School Meals (FSM6) in orange and the control group in blue. The pass rates can be visually quantified as the areas to the right of the vertical blue dotted line showing the qualifying score of 121.

![Description](11-plus/Bias_effect_size/output/buckinghamshire_FSM_effect_size_line185.png).

*Figure 1: Scores of candidates in receipt of Free School Meals compared to control (derived from BCC 2018)*
