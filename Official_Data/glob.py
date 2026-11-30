# Trying to understand the shapeshifting SPC data I have collected over the years ...

import pandas as pd
import glob

# Because this is just an exploration of the data, read from local disk. The same files are copied to:
# https://github.com/education-research/11-plus/tree/main/Official_Data/data
files = glob.glob('data/*csv.xz')
for f in files:
    spc = pd.read_csv(f, dtype=object, encoding='ISO-8859-1', low_memory=False)
    try:
        print(f, spc.geographic_level.unique())
    except:
        print(f, 'does not have geographic level field')

    try:
        print(f, spc.time_period.unique())
    except:
        print(f, 'does not have time period field')


# what is in the 2.7GiB file?  Excel appears to ignore attempt to it
# copy to local directory and try here ...

df = pd.read_csv('data/spc_school_level_api.csv')
print(df.shape)
# (5071293, 41) Only 41 columns but five times Excel's row limit.
# Check a single school.
print(df.school_name.unique().__len__(), 'schools in the dataset')
df2 = df.loc[(df.school_name == 'The Aldgate School')]

# This doesn't do anything except capture the actual column names in this dataset.
cols =  ['time_period', 'time_identifier', 'geographic_level', 'country_code', 'country_name', 'region_name',
         'region_code', 'school_urn', 'old_la_code', 'new_la_code', 'la_name', 'estab', 'school_name',
         'school_laestab', 'phase_type_grouping', 'trust', 'open_date', 'sex_of_school_description',
         'establishment_type', 'middle_school', 'all_through', 'hospital_school', 'religious_denomination',
         'admissions_policy', 'district_administrative_code', 'district_administrative_name', 'pcon_code',
         'pcon_name', 'ward_code', 'ward_name', 'urban_rural', 'school_postcode', 'academy_flag',
         'school_size', 'school_time',
         'attendance_pattern', 'sex', 'breakdown_topic', 'breakdown', 'pupil_count', 'pupil_percent']

