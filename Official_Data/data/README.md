# Schools Pupils and their Characteristics. 
The English Department for Education publish a lot of data but finding it can be challenging! The definitive starting point is [https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics](https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics) 
On that web page is an option to download all data as a zip file. Within that is all the data and the source data guidance from the DfE. Always refer to the horse's mouth first! 

One issue is that the DfE can be inconsistent over time in how they name things meaning something which extracts meaningful results from the data might not work with next year's data because a hyphen in the column name has been replaced by an an underscore or one of countless other minor changes. 
To provide myself with some stability I have compressed and copied the main SPC files to GitHub. (XZ compression algorithm is very efficient - about 10x compression, supported natively by Python Pandas library, and avoids GitHub max file constraints.) 
Academic years are always confusing. The publications are based on school census data and were previously identified by just the year so for example "2013" contains data relating to the academic year Sept 2012 to June 2013.
Up to 2022, the SPC data was for a single year at school level. From 2023 onwards, it was aggregated to LA level but included past years' data with a new attribute 'time_period'. From this point onwards, the year is not ambiguous (eg: 202425). 
After 2022, the main SPC zip file should contain full school level data. This gets quite large. (The latest is 2.7 GiB). If opening some of the older csv files with Python Pandas library, then using encoding='ISO-8859-1' and low_memory=False might increase the chances of it working. 

## Wide vs Long
The latest "school level API" is a bit of a beast. Dimensions: (5071293, 41). 5 million rows will not load into Excel! The data is in "long" rather than "wide" format. Wide is generally considered better for manual analysis of data whilst long is more efficient for pivot tables. (Someone has written a five minute illustration of the differences here [Wide versus long data](https://data.europa.eu/apps/data-visualisation-guide/wide-versus-long-data)) 

The SPC school level column names are: 

['time_period', 'time_identifier', 'geographic_level', 'country_code', 'country_name', 'region_name',
         'region_code', 'school_urn', 'old_la_code', 'new_la_code', 'la_name', 'estab', 'school_name',
         'school_laestab', 'phase_type_grouping', 'trust', 'open_date', 'sex_of_school_description',
         'establishment_type', 'middle_school', 'all_through', 'hospital_school', 'religious_denomination',
         'admissions_policy', 'district_administrative_code', 'district_administrative_name', 'pcon_code',
         'pcon_name', 'ward_code', 'ward_name', 'urban_rural', 'school_postcode', 'academy_flag',
         'school_size', 'school_time',
         'attendance_pattern', 'sex', 'breakdown_topic', 'breakdown', 'pupil_count', 'pupil_percent']

The last six columns can be filtered to return counts such as the number of part-time/full-time male/female key-stage/FSM-status/ethnicity. This provides a very good example of the spatially inefficiency of long format. The first 35 columns are repeated for each individual school a couple hundred times. It also makes the number of rows ~200/per school * ~22,600 schools = 5 million rows which makes it inaccessible to anyone who only has Excel. 

