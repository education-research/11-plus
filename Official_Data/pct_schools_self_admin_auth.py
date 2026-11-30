"""
  _____ _____   _____
 / ____|  __ \ / ____|
| (___ | |__) | |
 \___ \|  ___/| |
 ____) | |    | |____
|_____/|_|     \_____|

This script does the following
1) Defines a filter to select just regular state funded secondary schools.
2) Categorises each school as own admission authority [True|False]. (Community and Voluntary controlled schools'
arrangements are *normally* set by the LA (Wolfe 2013) although this isn't 100%).
3) Categorise as fully selective [True|False]. NB: There were 164 "grammar schools" until two merged to make 163.

"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from time import sleep
from matplotlib.ticker import PercentFormatter
matplotlib.use('Qt5Agg')

# Create empty dataframe.
out = pd.DataFrame(columns=['year', 'selective', 'pct_own_aa'])

# iterate over the available years.
# years = ['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022']
# Using np.arange() is a lot neater but returns integers and the loop was originally coded with y as a string.
for yi in np.arange(2010, 2027, 1):
    y = str(yi)
    print('Downloading and processing year', y, end='')
    url = 'https://raw.githubusercontent.com/education-research/11-plus/main/Official_Data/data/SPC_' + y + '.csv.xz'
    # loading 30 leftmost columns is sufficient.
    df = pd.read_csv(url, usecols=range(0, 30), encoding='ISO-8859-1', low_memory=False)
    sleep(3)  # Otherwise, Github gets stroppy.

    # Change column names so they are consistent! This will only change the name if the dictionary key matches so,
    # by changing it to something different and unique, any oversights are picked up.
    df = df.rename(columns={'Type of establishment':'estab_type', 'type_of_establishment':'estab_type',
                            'TypeOfEstablishment':'estab_type', 'TypeOfEstablishment (name)':'estab_type',
                            'typeofestablishment_name':'estab_type'})
    df = df.rename(columns={'Admissions policy':'admin_policy', 'Admissions Policy':'admin_policy',
                            'admissions_policy':'admin_policy'})
    df = df.rename(columns={'Phase of education':'phase', 'Phase-type grouping':'phase',
                            'phase-type_grouping':'phase', 'phase_type_grouping':'phase'})


    # 1) Filter just state funded mainstream secondary schools.
    if y == '2010' or y == '2011' or y == '2012' or y == '2013':
        # This filter does not include pupil referral/special schools
        df = df.loc[(df.phase == 'Secondary')]

    else:
        # This filter (also) does not include pupil referral/special schools
        df = df.loc[(df.phase == 'State-funded secondary')]

    # TEST with each year.  df.estab_type.unique()
    # This should not return any special schools because they were filtered out above.
    df['aa_flag'] = df['estab_type'].apply(lambda x: False if
    x == 'Community' or x == 'Community School' or x == 'Community school' or x == 'Voluntary controlled' or
    x == 'Voluntary Controlled School' or x == 'Voluntary controlled school'
    else True)

    df['selective'] = df['admin_policy'].apply(lambda x: True if
    x == 'Selective' or x == 'Selective (grammar)' else False)

    # If further checking is required, uncomment following two lines
    # path = 'output/test' + y + '.csv'
    # df.to_csv(path, index=False)
    # Further sanity check.
    gs = df[df['selective']].__len__()
    tot = df.__len__()
    print(' ... found', gs, 'selective schools out of a total', tot)

    # Work out percentage of selective schools which are own admissions authority
    tdf = df[df['selective']]
    # tdf['aa_flag'].value_counts(normalize=True).mul(100).astype(str) + '%'
    pct = tdf['aa_flag'].value_counts(normalize=True).loc[True]
    # Create a row to append to a summary table {year, selective, %own adm auth}
    out.loc[len(out)] = [y, True, pct]

    # Work out percentage of comprehensive schools which are own admissions authority. (Note the tilda '~')
    tdf = df[~df['selective']]
    # tdf['aa_flag'].value_counts(normalize=True).mul(100).astype(str) + '%'
    pct = tdf['aa_flag'].value_counts(normalize=True).loc[True]
    # Create a row to append to a summary table {year, selective, %own adm auth}
    out.loc[len(out)] = [y, False, pct]


out.to_csv('output/pct_schools_self_admin_authority.csv', index=False)
# Dataframe is 'long' which is better for plotting. Converting to 'wide' is better for a table in a document.

"""
 ____  _     ___ _____
|  _ \| |   / _ \_   _|
| |_) | |  | | | || |
|  __/| |__| |_| || |
|_|   |_____\___/ |_|
"""

out['Percent own admissions authority'] = out.pct_own_aa * 100
out['adm_pol'] = out['selective'].map({True: 'Selective', False: 'Non-selective'})

sns.set_theme(style='whitegrid')
# sns.set_palette(palette='bright')    # or 'colorblind' are contrasting for categorical data.
# Draw barplot by year and new admissions policy
g = sns.catplot(data=out, kind='bar', x='year', y='pct_own_aa', hue='adm_pol', # legend=False,
                errorbar='sd', palette='bright', height=6, aspect=2)
g.legend.set_title('')
g.despine(left=True)
g.set_axis_labels('', 'Percentage acting as own admissions authority', fontsize=16)
sns.move_legend(g, 'upper left', bbox_to_anchor=(0.05, 0.93), fontsize=14)
for ax in g.axes.flat:
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
plt.ylim(0, 1)
# The adjustment appears to depend on resolution of the monitor displaying it! This should work on HD.
g.figure.subplots_adjust(top=0.866, bottom=0.075, left=0.073, right=0.987, hspace=0.2, wspace=0.2)
g.figure.savefig('output/SPC.find_pct_own_auth_120.png', dpi=300)  # line numbers shift!

