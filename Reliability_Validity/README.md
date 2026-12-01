# Reliability and Validity

## Reliability

Each occasion someone sits a test their score varies and it is widely accepted that test providers should report the reliability of their assessments (Cronbach et al. 1997; Hutchison and Benton 2009; Newton 2005; The American ‘joint standards’ 1999). Hutchison and Benton explain the basic concept:

*“Direct estimation of measurement error is, conceptually, rather straightforward.*

- i. *A quantity is measured.*
- ii. *The same quantity is measured again, in the same way*
- iii. *The two measurements are compared.”* (2009, p.19)

In practice, getting candidates to sit each test twice is normally impractical but 11-plus tests typically consists around 150 homogenous test items with candidates having 30 – 40 seconds to respond to each item. This lends itself to dividing the test into two equal halves and checking the correlation between candidates’ scores for each half-test. When functionally identical tests to the 11-plus are used for low-stakes formative evaluations, confidence intervals are provided (GL Assessment 2024). This lack of transparency appears to be based on a policy to portray school admission tests as infallible. For example, the statutory framework controlling pupil admission appeals permits an argument that the child did not perform their best on the day of the test but does not countenance the possibility of any measurement errors in the test (Department for Education 2023).

Fortunately, due to a quirk in the way the test was administered in North Yorkshire data exists which can be used to work out test reliability. In North Yorkshire, children were invited to sit the same test, with different content, over two consecutive Saturdays. Figure 1 shows candidates’ scores across tests taken a week apart.

![correlations between candidates taking and retaking the same test](output/yorks_occasion_reliabiity_line126_ALL_SAS.png)

*Figure 1: Corrlations between candidates' first and second tests (NYCC 2016)*

The North Yorkshire test provides ideal data to determine the confidence intervals which Ofqual recommend stakeholders should be given (Johnson and Johnson 2010, p51) citing (Cronbach and Shavelson 2004, p 413).

To provide a concrete example, we assume an 11-plus exam consists of two conventionally standardised papers with μ=100, σ=15. The scores are added together and a pass mark of 220 set to qualify one quarter of candidates pass the test.

| **test** | **ρ** | **Σ** | **x** | **SEM in marks** | **SEM×1.96** | **low** | **high** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Non-Verbal | 0.8503 | 15 | 109 | 5.80 | 11.38 | 97.62 | 120.38 |
| Verbal | 0.8890 | 15 | 109 | 5.00 | 9.80 | 99.20 | 118.80 |
| Whole Exam | 0.9593 | 30 | 219 | 6.05 | 11.86 | 207.14 | 230.86 |

*Table 4: Typical 11-plus exam 95% confidence intervals (NYCC 2016)*

We can be 95% confident that the true score of a candidate with an observed score of 119, one mark below the pass mark, likes in the range between 207 and 231 marks.

## Validity

Ultimately, all the *reliability* of a test tells us is, if a candidate retook the same test, what degree of variance there would be between the two scores. A stopped clock is 100% reliable because it always returns the same time! Gorard points out the only information we have to tell us if a test is measuring what it should are the results of the test itself and criticises the approach of selecting test items that correlate well to maximise internal consistency whilst throwing out those that don’t as a “*bold claim \[which] actually confuses reliability for validity*” (2026, p.1372).

Coe et al. suggest the validity of the 11-plus test should be based on its ability to predict how children perform at the end of school exams (2008, p.20). We consider this self-evidently a perfect definition of validity given this is the entire raison d’être behind the 11-plus test. Coe et al found at best a 0.7 correlation between tests taken at age 11 and subsequent school exams. Using that best case figure we generated random bivariate data and found that a test that selects 25% of candidates incorrectly classifies about one in five candidates (see Figure 2).

![classification accuracy of a test with 70% predictive reliability](output/classification_accuracy.py_line136.png)

*Figure 2: Classification of a test with 70% predictive validity*

Our national survey of the 11-plus found 123,600 test were administered in 2024. This indicates that each year about 13,000 ten-year-olds are incorrectly told they have failed the test.

Gorard and Siddiqui say the test ***is*** a good predictor of subsequent exams at age 16 (Gorard and Siddiqui 2018, p.911). Superficially, this appears to be at odds with others but the crucial distinction is they were considering *cohorts* not *candidates*. Wiliam explains that for every candidate whose test score is lower than it should be, there is another whose score is correspondingly higher so the errors cancel each other out (Wiliam 2001).

With an individual candidate validity of $\rho_{candidate}$, and cohort size *n*, the cohort validity is:

$$
\rho_{cohort}=\frac{n\rho_{candidate}}{1+\left(n-1\right)\rho_{candidate}}
$$

This very rapidly converges towards one. Even with a cohort of just 200 students and a test with only 50% predictive validity, *cohort* validity is 99.5%.

## Bibliography

Coe, Robert, Karen Jones, Jeff Searle, Dimitra Kokotsaki, Azlina Mohd Kosnin, and Paul Skinner. 2008. *Evidence on the Effects of Selective Educational Systems A Report for the Sutton Trust*. The Sutton Trust. https://durham-repository.worktribe.com/output/1638563 (February 14, 2026).

Cronbach, Lee J., Robert L. Linn, Robert L. Brennan, and Edward H. Haertel. 1997. ‘Generalizability Analysis for Performance Assessments of Student Achievement or School Effectiveness’. *Educational and Psychological Measurement* 57(3): 373–99. doi:10.1177/0013164497057003001.

Cronbach, Lee J., and Richard J. Shavelson. 2004. ‘My Current Thoughts on Coefficient Alpha and Successor Procedures’. *Educational and Psychological Measurement* 64(3): 391–418. doi:10.1177/0013164404266386.

Department for Education. 2023. *School Admission Appeals Code*. https://www.gov.uk/government/publications/school-admissions-appeals-code.

GL Assessment. 2024. ‘Types of Scores’. https://support.gl-assessment.co.uk/knowledge-base/assessments/exact-support/understanding-results/types-of-scores (February 15, 2026).

Gorard, Stephen. 2026. ‘Judgement in Measurement and Analysis’. *International Journal of Research and Innovation in Social Science* 10(1): 1369–77. doi:10.47772/IJRISS.2026.10100109.

Gorard, Stephen, and Nadia Siddiqui. 2018. ‘Grammar Schools in England: A New Analysis of Social Segregation and Academic Outcomes’. *British Journal of Sociology of Education* 39(7): 909–24. doi:10.1080/01425692.2018.1443432.

Hutchison, Dougal, and Tom Benton. 2009. *Parallel Universes and Parallel Measures: Estimating the Reliability of Test Results*. The Office of Qualifications and Examinations Regulation.

Johnson, Sandra, and Rod Johnson. 2010. *Conceptualising and Interpreting Reliability.* Office of Qualifications and Examinations Regulation (OFQUAL). (2010). https://assets.publishing.service.gov.uk/media/5a814e92ed915d74e33fd7c7/2010-02-05-conceptualising-and-interpreting-reliability.pdf (February 14, 2026).

Newton, Paul E. 2005. ‘The Public Understanding of Measurement Inaccuracy’. *British Educational Research Journal* 31(4): 419–42. doi:10.1080/01411920500148648.

NYCC. 2016. ‘North Yorkshire 11-plus Scores 2016’. https://github.com/education-research (February 1, 2026).

The American ‘joint standards’. 1999. *The Standards for Educational and Psychological Testing*. The ‘Joint Standards’ of the American Educational Research Association, National Council on Measurement in Education and American Psychological Association. https://www.apa.org/science/programs/testing/standards (February 14, 2026).

Wiliam, Dylan. 2001. ‘Reliability, Validity, and All That Jazz’. *Education 3-13* 29(3): 17–21. doi:10.1080/03004270185200311.
