# National survey of the English 11-plus test

The “11-plus” exam is a test set by selective secondary schools in England aimed at predicting which individuals will perform best in their final GCSE exams taken when they are 16. It is the only high stakes test not regulated by the Office of Qualifications and Examinations Regulation (Ofqual). 
The way it operates is exceptionally opaque. There is no information about its reliability, how the scores are “standardised” to ensure selective schools fill all their places, or even basic information about the number of children impacted and the cost of providing this exam. Selective grammar 
schools have also been hostile to calls for the results of these tests, paid for with taxpayers’ money, is made available for independent objective research (Whittaker 2021).

Before considering the test, it is helpful to understand where it is used because since the 1944 Education Act, successive governments have failed to either fully implement or fully remove selective education. Figure 1 is derived from official data. (Details of how this was produced and the 
resulting data can be found in the online repository [Official Data](https://github.com/education-research/11-plus/tree/main/Official_Data))

![Choropleth map and bar chart showing selective school places in England](../Official_Data/output/selective_by_LA_composite.png)

*Figure 1: Percentage and numbers of children in selective schools (DfE data n.d.)*

Out of just over 150 local authorities, the majority have no grammar schools at all. The barchart shows the total number of children educated in light blue and those in selective schools in dark blue. Kent has the largest absolute number of children in selective schools but it also has 
the largest population of school children. 30.8% of state educated children in Kent are in selective schools but the figure for Trafford and Buckinghamshire is 35.5%. The lowest proportion of grammar school places in the 38 authorities where there is any is Devon which has 2%. A further 
117 local authorities do not have any ***fully*** selective schools, although this includes Hertfordshire which has several ***partially*** selective schools. The [data is here](https://github.com/education-research/11-plus/blob/main/Official_Data/output/selectiveness_by_LA_line105.csv).

## Scope of the survey

The 1998 School Standards and Framework Act prohibits the expansion of selection but allows existing arrangements to continue (UK Parliament 1998). Official data records there are 163 schools which use academic selection for 100% of the available places. There are no official records of
which schools use selection for only part of their intake. One study identified 30 schools using academic selection for a proportion of their intake (Wespieser K et al. 2017) but in the absence of official data this survey was limited to the 163 schools in England which select all of 
their pupils based on academic prior attainment.

Selection tests are commonly called ***The*** 11-plus, suggesting a uniform consistent measure used to determine whether children are “of grammar school standard”. The deregulation of education means this could not be further from the truth. 95% of selective schools determine their own 
admissions arrangements (See also the online repository explaining how [Official Data](https://github.com/education-research/11-plus/tree/main/Official_Data) was used to determine this.) Some schools set tests unique to the school. Sometimes, for historic reasons, local authorities 
organise this on behalf of schools in their locality. In other areas grammar schools form consortia with other nearby schools to set a shared test.

Information on any tests applicants need to sit before being considered for admission to these state funded schools is in the public domain but not always easy to find. For example, Slough Borough Council advise parents that the local test is run by the grammar schools and directs 
them to the *Slough Consortium website*. (Slough Borough Council 2025). Unfortunately, this website does not exist! The consortium schools *are* listed on member schools’ websites, however – catch-22 – you first need to know the schools’ names!

To ensure we captured all schools in our scope, we adopted a bottom up-approach, initially asking individual schools how many children sat the test for their particular school in autumn 2024 and how much this had cost. We invited schools to direct us to other relevant bodies if they 
acted on behalf of several schools. We obtained full responses on the numbers of children sitting the test but it was often harder to find the amount of taxpayer money spent on them. We are very grateful to the Information Commissioner in pointing out that any organisation providing 
public services must be aware of the need for transparency (Information Commissioner 2025).

To define the overall structure of the test we create a simple taxonomy based on the following attributes for each school:

- **Test organisation**: {grammar consortium, local authority, single school}
- **Test provider**: {GLA, DIY, FS, CEM}*
- **Group name**: Local authority, consortium. Schools which don’t share tests are in a “group” of one.

\*These abbreviations are expanded in the [National Survey Costs table](https://github.com/education-research/11-plus/blob/main/National_Survey/output/NationalSurveyCosts.csv)

### Data Analysis.

Information was often aggregated.  For example, The Buckinghamshire Grammar Schools (TBGS) tested 12,238 candidates at a cost of £336,465 on behalf of 13 grammar schools. We nominally assigned the mean figures to each school in the group.

19 schools write their own tests. There is still a cost to this from diverting staff from teaching activity so we applied the mean cost/candidate to the number of candidates to get an estimate of these hidden costs.

Kent is an anomaly. The council provide an entrance test for all 32 grammar schools in the county but seven of them also set their own tests because the county test does not qualify enough candidates to fill all their places. To represent the data at school level we divided the cost and 
candidate numbers of the county test between the 25 schools that *only* use it and assigned the full cost/numbers for the seven heterodox schools to those individual schools. This underestimates the true amount of taxpayer money on providing tests for the seven outsiders but the overall 
national figures are still correct.

### Summary of results – 57 varieties of 11-plus!

The local government authorities in Bexley, Gloucester, Kent, Medway, Redbridge, Warwickshire and the Wirral, still manage the test on behalf of about 60 grammar schools. 30 grammar schools set “standalone” tests unique to the individual school. The remaining 73 have “shared” tests that 
may cover as few as two schools. Larger consortia such as Buckinghamshire, Essex, Lincolnshire, Slough, Trafford and West Midlands have taken over responsibility for the test from the local authorities they reside in. For anyone trying to understand the 11-plus, the first hurdle is to 
identify which authority or quango is responsible for it. We identified at least 57 different varieties of the 11-plus although the further we checked detailed admissions arrangements the more we discovered that the results of otherwise seemingly identical tests were “standardised” differently.

[Group level results](https://github.com/education-research/11-plus/blob/main/National_Survey/output/NationalSurveyGroupLevel.csv) from the survey.

## Impact on mental health

The MP for Aylesbury recently asked whether the Department for Education had made an assessment of the impact the 11-plus has children's mental health and wellbeing. The schools minister confirmed that no assessment had been conducted, that grammar schools only educate 5% of children, 
and no children were obliged to sit the test (UK Parliament 2026). This feels rather insensitive towards parents living in Buckinghamshire who don’t have any option because the county operates a selective school *system*.

Whilst it is correct that grammar schools only educate about one in twenty children (Long, Maisuria Alpesh, and Danechi 2023) this response in the context of how many children it impacts appears disingenuous. In total, we found 123,601 individual tests taken in 2024. Some children sit 
multiple tests, so the number of candidates is lower than this figure. However, we did not include partially selective schools so on balance this number might be a reasonable estimate of the number of ten-year-olds that sit this test every year. The total number of Year-6 children in 
both state and independent schools in 2024 was 655,074. We conclude that the test itself impacts about one in every five every year.

[School level results](https://github.com/education-research/11-plus/blob/main/National_Survey/output/NationalSurveySchoolLevel.csv) from the survey.

## Poacher or gamekeeper?

Since we conducted the survey, Kent County Council announced that from September 2028 it will use Quest Assessments to provide tests for about eighteen thousand children that sit its tests each year (Kent Council 2026). Quest is an offshoot of Atom Learning, a company which made £15m in 
2025 from coaching children to pass the 11-plus (Companies House n.d.) Allowing a company whose core business model is coaching children to pass a school admissions test to write the test itself is the product of a system in which commercial interests are prioritised over any public interests.

## Visualising the 11-plus

Trying to visualise such a heterogenous test set by 163 individual schools is quite a challenge. The test can be organised by Local Authority, Consortium, or be “standalone”. There were four categories of test provider (including “DIY” which covered any school providing its own test.) 
We identified 57 unique groupings but gave up at that point because the test can vary from a boys school in a town to the girls school a few blocks away due to the inconsistent way it is “standardised”.

The national_survey_sankey.py script creates an interactive Sankey plot setting out the structure of the 2024 English 11-plus test. The width of each “pipe” is proportional to the number of children sitting that test. Hovering over the pipe displays the underlying data. To fully explore 
this visualisation, it needs to be downloaded from the repository and loaded into a browser. Figure 2 shows a static image of this diagram.

![Sankey diagram of the 2024 English 11-plus test](output/11+sankey-land(4300x2500).png)

*Figure 2: Sankey diagram of the 2024 English 11-plus test*

## Bibliography

DFe Data. ‘Get Information About Schools’. https://get-information-schools.service.gov.uk/.

Information Commissioner. 2025. IC-346599-M3V2 IC-346599-M3V2 *Freedom of Information Act 2000*. https://ico.org.uk/action-weve-taken/decision-notices/2025/05/ic-346599-m3v2/.

Long, Robert, Maisuria Alpesh, and Shadi Danechi. 2023. *Grammar Schools in England*. House of Commons Library. https://commonslibrary.parliament.uk/research-briefings/sn07070/ (February 14, 2026).

Slough Borough Council. 2025. ‘Secondary School Admissions’. *Slough Borough Council website*. https://web.archive.org/web/20251211150200/https://www.slough.gov.uk/school-admissions/secondary-school-admissions (February 15, 2026).

UK Parliament. 1998. Her Majesty’s Stationery Office *School Standards and Framework Act*. Her Majesty’s Stationery Office. https://www.legislation.gov.uk/ukpga/1998/31/contents (February 15, 2026).

UK Parliament. 2026. *Has the DfE Assessed the Impact of Selection at 11 on Children’s Mental Health*. https://questions-statements.parliament.uk/written-questions/detail/2026-11-10/41720.

Wespieser K, Sumner C, Garry J, Bernardinelli D, and Coiffait L. 2017. *The Performance of Partially Selective Schools in England*. National Foundation for Educational Research (NFER). https://www.nfer.ac.uk/media/t3njf5aw/the_performance_of_partially_selective_schools_in_england.pdf.

Whittaker, Freddie. 2021. ‘Report 11-plus Results and Link Them to Pupil Data, Say Campaigners and Academics’. *Schools Week*. https://schoolsweek.co.uk/report-11-plus-results-and-link-them-to-pupil-data-say-campaigners-and-academics/ (February 14, 2026).
