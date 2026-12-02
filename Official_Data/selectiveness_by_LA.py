"""
Parents in Kent were unaware that other parts of the country do not have to start preparing their children for
the 11+ from the age of three because other parts of the country do not have the 11-plus test. Polemicism aside,
this did come up in a meeting and prompted a quick look at the variation in the numbers and proportions of grammar
school places for each local authority based on DfE data here:
https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics

"""

import seaborn as sns
import matplotlib.ticker as mticker
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import geopandas as gpd
import matplotlib
import requests
import tempfile
import os
import geopandas as gpd
matplotlib.use('Qt5Agg')

print('\n\nDownloading ARCGIS shapefile. This can take a LONG time ... and sometimes returns http 202')
# ONS data is hosted with a stable ArcGIS Hub URL so this script should continue to work. If deprecated, check out
# the Counties and Unitary Authorities (December 2025) Boundaries UK BFE on https://hub.arcgis.com

url = "https://hub.arcgis.com/api/download/v1/items/3c4de074d98a4499b5b94fdd768b3c31/shapefile?layers=0"

with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tmp:
    r = requests.get(url)
    r.raise_for_status()
    tmp.write(r.content)
    tmp_path = tmp.name

gdf = gpd.read_file(tmp_path)
os.unlink(tmp_path)

# That loaded all of uk. We just want England.
gdf = gdf.loc[gdf.CTYUA25CD.str.startswith('E')]

# Preview map with no data in it
# gdf.plot()
# plt.show()

cols = ['new_la_code', 'time_period', 'la_name', 'sex_of_school_description', 'phase_type_grouping',
        'type_of_establishment', 'denomination', 'admissions_policy', 'urban_rural', 'academy_flag',
        'number_of_key_stage_3_pupils_years_7_to_9', 'number_of_key_stage_4_pupils_years_10_and_11']

# load SPC LA level data. (2023-24 data was the latest dataset when this was written. Not considered worth modifying.)
csv = 'https://raw.githubusercontent.com/education-research/11-plus/main/Official_Data/data/spc_LA_level_202324.csv.xz'
df = pd.read_csv(csv, usecols=cols)

# Filter records to select latest year and education phase "state funded secondary" (~3k remain).
df = df.loc[((df.time_period == df.time_period.max()) & (df.phase_type_grouping == 'State-funded secondary'))]

# The following filters remove double counted aggregate values.
df = df.loc[(
        (df.sex_of_school_description == 'Total') &
        (df.type_of_establishment == 'Total') &
        (df.denomination == 'Total') &
        (df.urban_rural == 'Total') &
        (df.academy_flag == 'Total')
)]

# Secondary schools often have sixth forms. To count *secondary* pupil numbers, add the KS3 & KS4 numbers
df['roll'] = df.number_of_key_stage_3_pupils_years_7_to_9 + df.number_of_key_stage_4_pupils_years_10_and_11

# Main dataframe now contains 151 counties' state funded secondary schools for a single year with four
# type of 'admissions_policy'. These types are Total, Non-selective, Selective and Unknown.
# Unknown are always non-selective (having extensively checked this before).

# check by examining the results look ok for a single county
check = df.loc[(df.la_name == 'Buckinghamshire')]
# Tidy up
check = check.drop(columns=['time_period', 'sex_of_school_description', 'phase_type_grouping',
                            'type_of_establishment', 'denomination', 'urban_rural', 'academy_flag',
                            'number_of_key_stage_3_pupils_years_7_to_9',
                            'number_of_key_stage_4_pupils_years_10_and_11'])

print(check.pivot_table(index='la_name', columns='admissions_policy', values='roll'))
sel = check.roll.values[1]
tot = check.roll.values[2]
print('CHECK:', sel, 'out of', tot, 'children in Bucks are in grammars. This is', sel/tot, 'of the total')

# PREP DATA for PLOTTING. THIS BIT DOES THE BAR CHART. I'm going to duplicate some code because it's easier.
# Seaborn normally prefers 'tall/long' data but this plot works by plotting both the total and then
# selective pupils on the same figure so the data needs to be transformed to a 'wide' format.
dfp = df.pivot_table(index='la_name', columns='admissions_policy', values='roll')
dfp = dfp.drop(columns=['Non-selective', 'Not applicable', 'Unknown'])
dfp = dfp.reset_index()
dfp.Selective = pd.to_numeric(dfp.Selective, errors='coerce').fillna(0).astype(np.int64)
dfp.Total = pd.to_numeric(dfp.Total, errors='coerce').fillna(0).astype(np.int64)
dfp = dfp.sort_values(['Selective', 'Total'], ascending=[False, False])
dfp['pct'] = dfp.Selective / dfp.Total

# need to add 'new_la_code' to dfp so it can be used for the choropeth map as well as the bar chart.
# create an 'index' dataframe that just maps LA name to new code
dfi = df[['new_la_code', 'la_name']]
dfi = dfi.dropna()
dfi = dfi.drop_duplicates()
# Use this to insert a new column new_la_code as per
# https://stackoverflow.com/questions/41511730/python-function-similar-to-vlookup-excel#41511789
dfp.insert(2, 'new_la_code', dfp['la_name'].map(dfi.set_index('la_name')['new_la_code']))
# print(dfp)
dfp.to_csv('output/selectiveness_by_LA_line105.csv', index=False)

"""
 ____    _    ____  ____  _     ___ _____
| __ )  / \  |  _ \|  _ \| |   / _ \_   _|
|  _ \ / _ \ | |_) | |_) | |  | | | || |
| |_) / ___ \|  _ <|  __/| |__| |_| || |
|____/_/   \_\_| \_\_|   |_____\___/ |_|

"""

f, ax = plt.subplots(figsize=(6, 45))
sns.set_color_codes('pastel')
sns.barplot(x='Total', y='la_name', data=dfp,
            label='Total pupils', color='b', edgecolor='w')
sns.set_color_codes('muted')
sns.barplot(x='Selective', y='la_name', data=dfp,
            label='Pupils in grammars', color='b', edgecolor='w')

plt.xlabel('Pupil Numbers (2023/24)')
plt.ylabel('Local Authority')

ax.legend(ncol=1, loc='lower right', fontsize=10)

# This adjusts the margins the same way the subplot configuration tool does manually. :-)
plt.subplots_adjust(left=0.35, bottom=0.05, right=1, top=1)

sns.despine(left=True, bottom=True)
for tick in ax.yaxis.get_major_ticks():
    tick.label1.set_fontsize(6)

ax.legend(prop=dict(size=6))
plt.show()

f.savefig('output/selectiveness_by_LA_line140.png', format='png', dpi=300)

"""
 _____  _      ____ _______ __  __          _____  
|  __ \| |    / __ \__   __|  \/  |   /\   |  __ \ 
| |__) | |   | |  | | | |  | \  / |  /  \  | |__) |
|  ___/| |   | |  | | | |  | |\/| | / /\ \ |  ___/ 
| |    | |___| |__| | | |  | |  | |/ ____ \| |     
|_|    |______\____/  |_|  |_|  |_/_/    \_\_|     
                                                   
This bit needs writing. Dataframe dfp has new la codes which should match the shapefile loaded above
which should allow me to plot where selective places are by proportions ... although I need to learn how!                                               

"""

merged = gdf.set_index('CTYUA25CD').join(dfp.set_index('new_la_code'))
merged['percent'] = merged.pct * 100
# set a variable that will call whatever column we want to visualise on the map
variable = 'percent'

# set the range for the choropleth
vmin, vmax = 0, 36

# create figure and axes for Matplotlib
fig, ax = plt.subplots(1, figsize=(12, 12))

# create map
merged.plot(column=variable, cmap='Blues', linewidth=0.8, ax=ax, edgecolor='0.8')

# Now we can customise and add annotations
# remove the axis
ax.axis('off')

# add a title
ax.set_title('Percentage of selective school places\nin Engand by unitary authority',
             fontsize=20, fontweight='bold', color='black')

# create an annotation for the  data source
ax.annotate('Source: geoportal.statistics.gov.uk, 2024',
            xy=(0.1, .08), xycoords='figure fraction',
            horizontalalignment='left', verticalalignment='top',
            fontsize=10, color='#555555')

# Create colorbar as a legend
sm = plt.cm.ScalarMappable(cmap='Blues', norm=plt.Normalize(vmin=vmin, vmax=vmax))
sm._A = []

plt.colorbar(mappable=sm, ax=ax)

# plt.ylabel('Percent selectivity', y=0.5, x=0.5)
plt.subplots_adjust(left=0.01, bottom=0.01, right=1, top=0.98)
plt.subplots_adjust(top=0.957, bottom=0.046, left=0.033, right=0.992, hspace=0.2, wspace=0.2)
# this will save the figure as a high-res png. Can also save as svg
fig.savefig('output/selectiveness_by_LA_line193.png', format='png', dpi=300)

