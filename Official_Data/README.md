# Official Data

The Department of Education (DfE) is part of the UK government but because education is fully devolved in Scotland, Wales and Northern Ireland, its jurisdiction is exclusively limited to England. As an outside observer, the DfE appears to have improved the way it routinely discloses data to make this more consistent since the early 2020s. This section of the repository describes how some of that data has been used.

## Schools Pupils and Characteristics (SPC)

The ‘SPC’ dataset covers a broad range of areas and is published annually. Websites can change but for some time now the URL [https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics](https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics) has offered an option to “explore and download data” then a further option to “download all data (zip)”. This contains over twenty datasets covering a broad range of school demographic information. There are almost 25,000 schools in England so most datasets are aggregated to local authority level. (A quick way to check is by finding the unique values in the geographic_level attribute. This will either be \[National, Regional, Local Authority] or just School.)

### Long verses wide format

The zip archive contains two school level datasets. One is “long” the other “wide”. (There is a simple example of the two layouts here [Wide versus long data](https://data.europa.eu/apps/data-visualisation-guide/wide-versus-long-data).) Long format data is considered better for complex aggregations and visualisation of data but results in a lot of duplication. The long version of the SPC has over 200 rows of data for each school which repeat 35 school level attributes. The result is a 3GiB csv file with over five million rows which can’t be loaded into Excel with its limit of $2^{30}$ (slightly over one million) rows.

The wide version contains one row per school with each attribute in its own column resulting in about 270 columns. This is the easiest human readable format. The path to this file is:

./supporting-files/spc_school_level_underlying_data_YYYY.csv

Copies of all school level wide format data from 2010 onwards can be found here:

https://github.com/education-research/11-plus/tree/main/Official_Data/data/SPC_YYYY.csv.xz

(Caveat: data encoding has not been consistent over the years. Additional work is required to use these data for longitudinal studies.)

## Schools level data

School level data includes the following attributes which can be useful filters.

| Attribute | values |
| --- | --- |
| la_name | Name of the local authority |
| phase_type_grouping | Distinguishes between state/private primary/secondary schools. |
| typeofestablishment_name | The legal governance model of the school. |
| denomination | Useful for identifying and categorising faith-based schools but the category types are not strictly enforced so some caution is advisable. |
| admissions_policy | Can be used to identify the 163 fully academic selective schools in England but not partially selective schools. |
| academy_flag | Set to \[Academy \| Independent \| LA Maintained] |

Phase grouping and admissions policy can be used to determine both the numbers and proportions of children attending state funded selective schools in each local authority. This reveals the extent to which the “supply” of selective schools is unevenly distributed across England. 
(See Python script selectiveness_by_LA.py).

Out of just over 150 local authorities, the majority have no grammar schools at all. Only 38 authorities have any selective schools and the proportion of children they education ranges from under 2% in Devon, to 37.7% in Trafford.

![Choropleth map showing percentage of grammar school places by local authority](output/SPC.selectiveness_by_LA_line179.png)

In the 1990s, the majority of schools operated under legislation set by Parliament. This regulated the curriculum, teachers’ pay, admissions and exclusions (Wolfe 2013). During the debate on the 2010 Academies Act, SoS for Education Michael Gove argued that deregulation of schools 
would make it “easier for failing schools to be placed in the hands of great sponsors to turn them round, for good schools to take faltering schools under their wing and for all children from disadvantaged backgrounds to benefit from academy status.” He defended the bill, arguing that the 
"dynamic innovation... that academies can bring could lead to significant improvements... in ways that enhance the overall quality of the state education system." (Academies Bill \[Lords] 2010).

“*For community and voluntary controlled schools the admission authority is usually the local authority … Governing bodies are the admission authorities for foundation schools (including Trust schools) and voluntary aided schools.*” (Department for Education 2021). 
Extracting the governance model recorded against each school from 2010 onwards shows that over 90% of secondary schools now determine their own admissions arrangements. The figure is over 95% for academically selective schools. (See Python script pct_schools_self_admin_auth.py)

![graph showing percentage of schools acting as own admissions authority since 2010](output/SPC.find_pct_own_auth_120.py_line62.png)

## Cross border migration data

The SPC dataset also includes cross border migration data which shows the number of children living in each local authority and the local authority they are educated in. This can give some insights into the effects selective schools may have on their surroundings, although it is not ideal because it does not show what type of school children are attending.

This diagram shows the numbers of Y7 children in 2024 moving between Buckinghamshire and its seven neighbouring authorities which account for the highest migration. (See Python script LAmigration.py which can be modified to select different local authorities.)

![Diagram of cross border migration to/from Buckinghamshire and neighbouring counties](output/LAmigration_line127.png)

The width of the “pipes” between each authority shows the proportion of migration. Only a few percent of children are educated outside their home local authority so to make the migration more readable the “pipes” have been increased five-fold. The colour shows the direction. For example, blue pipes show children living in Buckinghamshire going to school in other counties. Other colours coming into Buckinghamshire show inward migration.

The largest flows out of Bucks are **to**

- Oxfordshire (2.58%),
- Herts (2.19%), and
- Windsor/Maidenhead (1.78%).
- (Only 0.88% go from Bucks to also selective Slough.)

The biggest inward flows are **from**

- Slough (3.36%).
- Windsor/Maidenhead (1.82%)
- Milton Keynes (1.39%).

It is a reasonable conjecture that inward migration is driven by parents in neighbouring local authorities sending their children to selective schools in Buckinghamshire and the outward flows are children who failed the Buckinghamshire test whose parents do not want them to attend a Secondary Modern school. The largest single migration is from Slough towards Buckinghamshire, but Slough also has selective education. This suggests the Slough 11-plus test is harder to pass. This inference would be very easy to validate by calibrating the results of children who sit the Buckinghamshire and Slough tests against their KS2 SATs. This is not possible because the grammar schools reject any suggestions that the 11-plus results should be added to the NPD to enable independent objective research (Whittaker 2021).

## Secondary school performance data

From 2010/11 to 2018/19 the DfE published secondary school performance data in files named england_ks4final.csv. Copies of these can be found here: [https://github.com/education-research/11-plus/tree/main/Official_Data/data](https://github.com/education-research/11-plus/tree/main/Official_Data/data). The data refer to the cohort of children in their final year of secondary school. There is some latency in these results being published.

The prior attainment information is based on the KS2 SAT exams which those children that make up the Year11 cohort took five years earlier at the end of their primary school. These are categorised as High, Mid, or Low prior attainment. Up to 2018/19 the school level data disclosed also included the cohort’s mean KS2 scores (KS2APS). This provided a continuous measure of cohort prior attainment.

Prior attainment measures do not include children who join a secondary school from fee-paying primary schools who do not sit the KS2 test. Another issue with this measure is the illegal “off-rolling” whereby children predicted to underperform in final exams, relative to their prior attainment are excluded which is an under-researched issue (Whitehouse 2022).

Covid understandably disrupted school performance data. This seems to have prompted the DfE to rethink the way it publishes data which, subjectively speaking, has mostly resulted in great improvements. A description of how to access this data can be found here [Key stage 4 institution level - Performance](https://explore-education-statistics.service.gov.uk/data-catalogue/data-set/bf138f04-daa2-4759-b950-937a17a4c675). The program ks4.py will automatically download the latest data into Python/Pandas. The only critique is that the data no longer includes the continuous KS2APS variable which would only have added another one column to the existing 130. The only prior attainment data is the categorical \[High|Mid|Low] measure.

![Screenshot of data showing filtration columns](output/ks4.py_screenshot.png)

The structure of the data is really a mix of “wide” and “long”. (See definitions above.) The first 13 columns of data identify the institution. These are followed by seven columns which allow the data to be filtered to select sex, free school meal eligibility, prior attainment, and mobility (see screenshot). The remaining 110 “wide” columns provide detailed information on final exam results.

## House of Commons library.

The House of Commons Research and Information team provide impartial research, analysis and statistics to support MPs scrutinising legislation and developing policy. These have included graphs of both the number of selective schools and the proportions of children they educate but as separate plots (Long, el al 2023).

The House of Commons Library team were kind enough to share the underlying data allowing both these values to be plotted on the same x-axis so they could be compared over time. (See: selection_since_1967.py)

![House of Commons Library data on grammar school](output/selection_since_1967_line61.png)

The first policy change to the 1944 Education Act was Labour’s 1965 circular instructing Local Education Authorities (LEAs) to submit plans to move to fully comprehensive education. In 1967, 1,236 grammar schools were educating 24.5% of state school children. The in both the number of institutions and the proportion of children they educate track each other well until around 1988, when the Education Act introduced its quasi-market.

After 1988 the number of grammar schools has remained relatively flat but the proportion of children attending them gradually increased from 3.1% to 5.3%.

## Freedom of information requests

These can be a useful way to obtain additional information to the routine publications as long as care is taken to avoid requesting any no personal identifiable data. Where the National Pupil Database is missing information about children’s KS2 SATs, taken in their final year of primary school, 
this is normally because they attended a private school. The exception is children who arrived in the UK after primary school age but these numbers are insignificant so it is a safe assumption that lack of KS2 SATs is in indication of coming from a private school. Adding this information reveals 
the inverse relationship between the proportion of privately educated children admitted to selective schools and the proportion of children entitled to Free School Meals admitted. (See private_educated.py.)

![Plot of inverse relationship, %private school x %free school meals](output/private_educated_line162.png)

## Bibliography

‘2010 Academies Bill \[Lords]’. 2010. https://hansard.parliament.uk/commons/2010-07-19/debates/10071915000001/AcademiesBill(Lords).

Department for Education. 2021. *School Admissions Code*. Department for Education. https://www.gov.uk/government/publications/school-admissions-code--2 (February 14, 2026).

Long, Robert, Maisuria Alpesh, and Shadi Danechi. 2023. *Grammar Schools in England*. House of Commons Library. https://commonslibrary.parliament.uk/research-briefings/sn07070/ (February 14, 2026).

Whitehouse, Megan. 2022. ‘Illegal School Exclusion in English Education Policy’. *Emotional and Behavioural Difficulties* 27(3): 220–30. doi:10.1080/13632752.2022.2092274.

Whittaker, Freddie. 2021. ‘Report 11-plus Results and Link Them to Pupil Data, Say Campaigners and Academics’. *Schools Week*. https://schoolsweek.co.uk/report-11-plus-results-and-link-them-to-pupil-data-say-campaigners-and-academics/ (February 14, 2026).

Wolfe, David. 2013. ‘Articles Schools: The Legal Structures, the Accidents of History and the Legacies of Timing and Circumstance’. *Education Law Journal*: 100–113.
