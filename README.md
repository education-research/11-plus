# High Stakes Academic Selection in England. 

This repository contains the data and programs underpinning research into the academic selection tests still used by some schools in England to determine which pupils they will admit. The test is commonly called the “11-plus” test because it determines children’s education from that age onwards. Data relating to this plus test is exceedingly difficult to obtain for independent research but the authors have been very persistent.

The 11-plus repository covers several studies. Each is organised under its own branch containing the relevant data, code and output. The overall structure looks like this:

![Layout of this repository](zMisc/GitHub_structure.png).


Programs are written in Python and will run under any text-based installation with the relevant libraries installed. Scripts read their input data directly from the repository but if running locally will require an ./output directory to write to.

The output directory contains copies of all the output including material not in the paper. Data is normally output as a CSV file but includes a few Excel workbooks. Graphs are normally created as png files. Output file names reference the code that created them which in turn references the data used. Any artefact in the output directory can be traced back to the data and code used to create it. A README file associated with each study contains a description of the data, its analysis, and the results. Openly publishing the data and code this way means the methods can be independently scrutinised and others are able to adapt and build on the work done.

### Brief description of each study

| **Study** | **Description** |
| --- | --- |
| [Bias_effect_size](https://github.com/education-research/11-plus/tree/main/Bias_effect_size) | This research quantifies the effect of coaching and using newly published data compares this to the effects of candidates’ relative age and socio-economic status (SES) for the first time. Effect sizes for all three are calculated facilitating an objective comparison of the impact each has on 11-plus test scores. |
| [Bias_linear_regression](https://github.com/education-research/11-plus/tree/main/Bias_linear_regression) | This builds on the effect size study using additional rare and difficult to source data. This concludes socio-economic status accounts for 12 times the variance in 11-plus scores compared to candidates’ ages. Adjustments are made for age but not SES. |
| [League_Tables](https://github.com/education-research/11-plus/tree/main/League_Tables)    | This compares the “league tables” published by the Times Newspaper which describes itself as the definitive source of information on school performance but is based on raw exam results. Official data shows that over 90% of the variation of a school’s final exam results can be explained by the students they admit. |
| [Reliability_Validity](https://github.com/education-research/11-plus/tree/main/Reliability_Validity) |The purpose of the 11-plus test is to predict which individual pupils will perform well in the end of school exams they take aged 16. The results of the 11-plus test should be added to the National Pupil Database which would make determining this a trivial matter but grammar schools resist allowing the results to be available to independent researchers. Classification accuracy is modelled using bivariate data. We conclude about 10% of candidates are incorrectly told they have failed the test but the test is extremely effective at selecting a cohort which will get good exam results for the school.  |
| [National_11+survey](https://github.com/education-research/11-plus/tree/main/National_11+survey) | The English 11-plus test is unregulated. There are no official statistics relating to the test. Ours is the first national survey of the test. In 2024 123,601 11-plus tests were taken at a cost of £3.2million. This does not include administration which we estimate doubles the cost of this test which is born by the taxpayer.  |
| [Official_Data](https://github.com/education-research/11-plus/tree/main/Official_Data) | A collection of data and programmes based on official Department of Education data. This information is in the public domain, but not always easy to locate or interpret.  |

The paper is currently under peer review. Anonymous contact can be made via [Discussions](https://github.com/education-research/11-plus/discussions/1.)
