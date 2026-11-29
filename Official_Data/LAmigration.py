"""
How many secondary school pupils travel in and out of each local authority?
The SPC "cross border movement" dataset downloaded from here:
https://explore-education-statistics.service.gov.uk/data-catalogue/data-set/56f3447c-3950-4075-9aab-4ddc62977806

Script creates an example chord diagram showing migration between Buckinghamshire and its seven main neighbours.
Code initially created a triangular correlation diagram but with 152 LAs this is unreadable. (Commented out)

"""

import numpy as np
import pandas as pd
# import datetime
# import seaborn as sns
# import matplotlib.pyplot as plt
# import statsmodels.formula.api as smf
# from matplotlib import pyplot
from pycirclize import Circos
import matplotlib
matplotlib.use('Qt5Agg')

# Data source - see comments at head.
# Script worked with data downloaded in 2024. Dataset includes multiple years with new year added every year.
# cbm = pd.read_csv('data/spc_cbm_20240904.csv')   # cbm = Cross Border Migration

# Bad news. GitHub complains when file is > 25MiB.
# Good news. 7zip reduces 25MiBs to 1.2MiBs with XZ compression and Pandas can open it natively.
url = 'https://raw.githubusercontent.com/education-research/11-plus/main/spc/spc_cbm_20261128.csv.xz'
cbm = pd.read_csv(url, low_memory=False)

# Initial dataset has 81705 records. Filter first by rows. (# of remaining records will change if source is updated.)
cbm = cbm.loc[(cbm.time_period == cbm.time_period.max())]  # 11611 records remain
cbm = cbm.loc[(cbm.geographic_level == 'Local authority')]  # 10741 records remain
# cbm = cbm.loc[(cbm['phase-type_grouping'] == 'Secondary')]  # The lack of consistency can be infuriating!
cbm = cbm.loc[(cbm['phase_type_grouping'] == 'Secondary')]  # 3989 remain
# Remove boarders, although TBH they are few and don't make much difference.
cbm = cbm.loc[(cbm['boarder'] == 'Not a boarder')]  # 1771 remaining
# Select just Y7. This gives most recent trend for secondary schools (or would do if I got the latest CBM data!)
cbm = cbm.loc[(cbm.ncyear == '7')]  # 154 remaining.
# There are just a couple of hundred pupils Educated in but not living in England
cbm = cbm.loc[(cbm.la_name != 'Outside of England and unknown')]  # 153 local authorities remaining
# At this point, cbm has been filtered to one row per LA with all columns.

# Next lose some unwanted columns but make a copy first.
cbmf = cbm.copy()
dc = ['time_period', 'time_identifier', 'geographic_level', 'country_code', 'country_name',
      'region_code', 'region_name', 'old_la_code', 'new_la_code', 'phase_type_grouping', 'boarder',
      'ncyear', 'resident_headcount', 'school_in_la', 'school_outside_la']

cbm = cbm.drop(dc, axis=1)

#  The where educated columns, Cumbria and Northamptonshire, relate to LAs that no longer exist so also remove these
# (Could've been included in the line above but this is clearer.)
cbm = cbm.drop(['Cumbria', 'Northamptonshire'], axis=1)

# What should be the row index is in the first column (more Excel and less Python/Pandas)
cbm = cbm.set_index('la_name')

"""
# cbm should now be a square matrix. 153 × 153
# Rows show where Y7 are educated. Columns where they live. 
# However ... LA names in columns use underscores. Rows use spaces!! %~) For example, 2,871 Y7 children living in 
# "Newcastle upon Tyne" are educated in the different LA "Newcastle_upon_Tyne"!

# Sort the rows, invert the matrix, extract the column names, sort the rows, flip the matrix back ... 
# This is vulnerable to DfE changing how they encode LA names in future! 
# Export to CSV before and after renaming rows/cols to check.
# cbm.to_csv('output/spc_cbm_before.csv')
"""

cbm = cbm.sort_index()  # Sort the rows
cbm = cbm.T             # Transpose
csort = cbm.columns     # This makes a copy of the sorted row names (which are now columns)

cbm = cbm.sort_index()  # This sorts what was the columns (because we transposed the matrix)
# cbm.to_csv('output/spc_cbm_mid.csv')
cbm = cbm.T             # Flip back to cols=where they live, rows=where educated
rsort = cbm.columns
cbm.columns = csort
# cbm.to_csv('output/spc_cbm_after.csv')
# Any errors from column/row renaming should be fairly obvious. The final matrix should have most values on the
# leading diagonal because most children are educated in their home LA. For good measure print the mapping.
for i1, i2 in zip(csort, rsort):
    print(i1, 'was renamed', i2)

"""
# This block created a pairwise map of migrations. Not that useful! 
# Generate a mask for the upper triangle
mask = np.triu(np.ones_like(cbm, dtype=bool))
# Set up the matplotlib figure
f, ax = plt.subplots(figsize=(9, 9))
# Generate a custom diverging colormap
cmap = sns.diverging_palette(230, 20, as_cmap=True)
# Draw the heatmap with the mask and correct aspect ratio
sns.heatmap(cbm, mask=mask, cmap=cmap, vmax=.3, center=0,
            square=True, linewidths=.5, cbar_kws={"shrink": .5})

plt.subplots_adjust(left=0.26, bottom=0.2, right=1.0, top=1.0, wspace=0.2, hspace=0.2)
f.savefig('output/LAmigration-v2.py-line74.png', dpi=300)

"""

def plot_chord(a):
    """
    Takes an array of local authorities and plots a chord diagram selecting just those from global cbm data
    Chord diagram docs here https://moshi4.github.io/pyCirclize/chord_diagram/
    To highlight the migration aspect, diagonal values are divided by five.
    :param a: array of local authorities matching cols/rows in cbm
    :return: Nothing. Outputs the graph as png file
    """
    # Create a temporary dataframe with just rows/cols in the passed array
    tdf = cbm[a].copy()
    tdf = tdf.T
    tdf = tdf[a]
    tdf = tdf.T
    np.fill_diagonal(tdf.values, np.diag(tdf) / 5)

    circos = Circos.chord_diagram(tdf,
                                  space=3,
                                  r_lim=(93, 100),
                                  cmap="tab10",
                                  ticks_interval=1500,
                                  label_kws=dict(r=94, size=9, color="white"),
                                  )

    fig1 = circos.plotfig()
    fig1.savefig('output/LAmigration_line127.png', format='png', dpi=200)


# Use the above function to create a chord diagram with just the local authorities.
las = ['Buckinghamshire', 'Central Bedfordshire', 'Hertfordshire', 'Hillingdon', 'Milton Keynes',
       'Oxfordshire', 'Slough', 'Windsor and Maidenhead']

plot_chord(las)

