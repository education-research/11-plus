# League tables

The Times newspaper makes the bold claim, “*The Parent Power league tables from The Times and Sunday Times provide the definitive ranking of Britain’s top schools helping you to make the most informed choice about where your child can flourish.”* (Times Newspaper 2024). The Times ranks each secondary school based on its percentage of GCSE exam results at grades 7, 8, or 9, 9 being the highest grade awarded. This appears to be a self-reported metric because, under the section describing its methodology the Times explains, “*if a school does not appear it is most likely because it did not respond to our requests for its A-level and GCSE results…*” (Rodrigues, Nick et al. 2024)

We do not question the Times’ self-proclaimed supremacy in shaping public opinion but its conclusion that, “*Grammar schools are still the highest-performing schools in the state sector.*” (Griffiths et al, 2024, p.2) based solely on raw exam results brings to mind Gorard and Siddiqui’s fundamental observation:

“*This seems to confuse some commentators, members of the public and even policy-makers who assume that these good results are largely due to what happens in the school rather than the nature of the children selected*”. (2018, p.911)

Even the education regulator Ofsted, who one might expect to be more objective, appear to conflate matters. In 2003, the National Audit Office found their judgements were related to raw academic achievement (as cited by West 2010).

## Methodology

We wanted to determine what proportion of the Times’ highest ranked schools performance could be explained by prior attainment. The script *ParentPower\_downloads.py* was used to download the Times’ list of top 400 state schools. 36 of these are in devolved nations and 3 were missing data leaving us with 361 English state schools which the Times rank. These were matched to two official Department of Education measures:

- KS2APS: Cohort mean prior attainment from tests taken at the end of primary school (Key Stage 2 exams).
- Attainment 8. Cohort mean exam results based on their best eight exam results.

Figure 1 shows KS2APS (prior attainment) as a predictor for both the official school level raw exam results measure Attainment 8 and the Times’ rating.

![Parent Power ratings compared to DfE data ](output/ParentPowerPlot-composite.png)

*Figure 1: 2024 Parent Power ratings compared to DfE data (DfE data n.d.; Times Newspaper 2024)*

The Times results (on the right) included some outliers so linear regression was used to find the best fit model and calculate the residuals. Two schools reported Times’ rating were far in excess of what would be expected from the prior attainment of their cohorts. These were removed and linear regression applied to the remaining 359 schools. The results are in Table 1.

| Formula | R-square | Intercept | coefficient | pval Intercept | pval coefficient |
| --- | --- | --- | --- | --- | --- |
| Times rating ~ KS2score | 83.52% | -503.87 | 5.06 | 2.35E-130 | 7.47E-142 |
| Attain8 ~ KS2score | 90.10% | -231.85 | 2.70 | 1.05E-148 | 2.28E-181 |
| Times rating ~ Attain8 | 95.29% | -71.86 | 1.90 | 4.88E-165 | 5.13E-239 |

*Table 1: linear regression on school performance metrics*

90.1% of the official raw exam results explained by cohort prior attainment. This wasn’t quite so good at predicting the Times’ measure of school performance but still accounted for 83.5% of the observed variability. This very clearly demonstrates that the Times definition of “*high performing*” schools are those that have successfully engineered their admissions arrangements to admit cohorts with the highest prior attainment. 36.5% of the schools on the Times’ list are fully selective. A further 10.5% are partially selective. Even though academic selection is marginal in the context of all school admissions it dominates the Times’ ranking.

## Bibliography

Bainbridge, Alan, Tom Troppe, and Joanne Bartley. 2022. ‘Responding to Research Evidence in Parliament: A Case Study on Selective Education Policy’. *Review of Education* 10(1): e3335. doi:10.1002/rev3.3335.

CooperGibson Research. 2017. *Understanding Schools’ Responses to the Progress 8 Accountability Measure*. Department for Education.

DfE Data. ‘Get Information About Schools’. https://get-information-schools.service.gov.uk/.

Gorard, Stephen, and Nadia Siddiqui. 2018. ‘Grammar Schools in England: A New Analysis of Social Segregation and Academic Outcomes’. *British Journal of Sociology of Education* 39(7): 909–24. doi:10.1080/01425692.2018.1443432.

Griffiths, Sian, Helen Davies, and Nick Rodrigues. 2024. ‘PARENT POWER School League Tables 2025: The Best UK Secondary Schools Revealed’. *The Sunday Times*: 5.

Rodrigues, Nick, Zoe Dare-Hall, Eleanor Doughty, Jayne Dowley, Gary Cansell, Tim Clifford, Rob Kingston, Rachel Roberts, and Lottie Tellyn. 2024. ‘Parent Power. The Definitive Guide to Top Secondary Schools in the UK’. *The Times*: 1–26.

Times Newspaper. 2024. ‘Best Schools in the UK 2025’. *Best schools in the UK 2025*. https://web.archive.org/web/20241207211902/https://www.thetimes.com/best-schools-league-table.

West, Anne, and Hazel Pennell. 2000. ‘Publishing School Examination Results in England: Incentives and Consequences’. *Educational Studies* 26(4): 423–36. doi:10.1080/03055690020003629.
