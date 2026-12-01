"""
Data provided by North Yorks County Council:
https://www.whatdotheyknow.com/request/linked_data_on_11_tests#incoming-986716
Needs downloading. This script expects to find in subdirectory called 'data'.

The script compares linked results from candidates sitting the "same" test (different questions) two consecutive weeks.
The data includes both raw and age standardised test results. As expected, the reliability coefficient (correlation
between the scores on each occasion) is higher with raw results.

Version 1 used raw scores
Version 2 rewritten to work with standardised scores (more realistic)
Version 3 added scatter plots and linear regression (not used)
Version 4 renames column names and writes data out to csv.

"""

# import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use('Qt5Agg')

xls = 'https://raw.githubusercontent.com/education-research/11-plus/main/Reliability_Validity/data/NorthYorkshire_FOI_N2526.xlsx'

rip = pd.read_excel(xls, 'Ripon Grammar School ')
erm = pd.read_excel(xls, 'Ermysteds Grammar School ')

# col names are identical so ...
scores = pd.concat([rip, erm], ignore_index=True)
del rip
del erm

# Remove the dates, raw scores and total. (Column headers are not clear!)
cols = ['1st test NVR', '2nd Test NVR', '1st test VR ', '2nd test VR ',  'Score']
scores.drop(cols, axis=1, inplace=True)

# Give remaining columns some sensible names
# cols = ['Area', 'NVR_1_Raw', 'NVR_1_SAS', 'NVR_2_Raw', 'NVR_2_SAS', 'VR_1_Raw', 'VR_1_SAS', 'VR_2_Raw', 'VR_2_SAS']
# Give remaining columns even more sensible names!
cols = ['Area', 'NVR_Raw_1', 'NVR_SAS_1', 'NVR_Raw_2', 'NVR_SAS_2', 'VRR_Raw_1', 'VRR_SAS_1', 'VRR_Raw_2', 'VRR_SAS_2']

scores.columns = cols

scores['Tot_Raw_1'] = scores.NVR_Raw_1 + scores.VRR_Raw_1
scores['Tot_SAS_1'] = scores.NVR_SAS_1 + scores.VRR_SAS_1
scores['Tot_Raw_2'] = scores.NVR_Raw_2 + scores.VRR_Raw_2
scores['Tot_SAS_2'] = scores.NVR_SAS_2 + scores.VRR_SAS_2

# Build empty table with columns for each test type and define a couple of dictionaries.
dfa = pd.DataFrame(columns=['NVR_Raw', 'NVR_SAS', 'VRR_Raw', 'VRR_SAS', 'Tot_Raw', 'Tot_SAS'])
time  = {'NVR':40, 'VRR':50, 'Tot':90}
items = {'NVR':75, 'VRR':80, 'Tot':155}

# Iterate across the columns to build the table
for col in dfa.columns:
    # print('update time row for column', col, 'with', time[col[:3]])
    t = time[col[:3]]
    i = items[col[:3]]
    si = t * 60 / i
    print('update column', col, 'with', t, i, si)
    dfa.at['time', col] = t
    dfa.at['items', col] = i
    dfa.at['secsitem', col] = si
    dfa.at['sample_size', col] = scores.__len__()

    for method in ['pearson', 'kendall', 'spearman']:
        # work out each correlation
        cor = scores[col + '_1'].corr(scores[col + '_2'], method=method)
        cor = round(cor, 4)
        # write cor to dataframe.
        print(f'update [{method}, {col}] with {cor}')
        dfa.at[method, col] = cor


for col in dfa.columns:
    # loop over statistical measures
    for stat in ['mean', 'skew', 'kurt', 'std']:
        for test in ['_1', '_2']:
            row = stat + test
            # print(f'row = {row}, col = {col}, stat = {stat} test = {test}')
            # This was horrendously complex to derive but is an efficient vectorised solution
            val = getattr(scores[col + test], stat)()
            val = round(val, 4)
            dfa.at[row, col] = val


dfa.to_csv('output/yorks_occasion_reliability_line95.csv')

"""
 _____  _      ____ _______ _____ 
|  __ \| |    / __ \__   __/ ____|
| |__) | |   | |  | | | | | (___  
|  ___/| |   | |  | | | |  \___ \ 
| |    | |___| |__| | | |  ____) |
|_|    |______\____/  |_| |_____/ 
                                  
"""

def plotyorks(x, y, t, xl, yl):
    """
    :param x: string containing the x-value in scores.
    :param y: string containing the y-value in scores.
    :param t: string what to call the version written to file.
    :param xl: label for x-axis
    :param yl: label for y-axis
    :return:
    jointplot with KDE margins look good but not a figure level function so have to create three individual plots
    then use image editing software to join them together.
    """
    mx = pd.concat([scores[x], scores[y]], ignore_index=True).max()
    mn = pd.concat([scores[x], scores[y]], ignore_index=True).min()
    f = sns.jointplot(scores, x=x, y=y, hue='Area')
    plt.legend(ncol=1, loc='upper left', fontsize=8)
    plt.xlim(mn -2, mx + 2)
    plt.ylim(mn -2, mx + 2)
    c = scores[x].corr(scores[y])
    c = round(c, 4)
    c = t + '\nρ=' + str(c)
    f.ax_joint.text(mx * 0.85, mn * 1.05, c)
    f.set_axis_labels(xlabel=xl, ylabel=yl)
    f.savefig('output/yorks_occasion_reliabiity_line126_' + t + '.png', format='png', dpi=300)
    del f, mx


plotyorks('NVR_Raw_1', 'NVR_Raw_2', 'Non-Verbal Raw',
          'Non-Verbal Reasoning FIRST TEST raw scores', 'Non-Verbal Reasoning SECOND TEST raw scores')
plotyorks('VRR_Raw_1', 'VRR_Raw_2', 'Verbal Raw',
          'Verbal Reasoning FIRST TEST raw scores', 'Verbal Reasoning SECOND TEST raw scores')
plotyorks('Tot_Raw_1', 'Tot_Raw_2', 'Total Raw',
          'Total FIRST TEST raw scores', 'Total SECOND TEST raw scores')
plotyorks('NVR_SAS_1', 'NVR_SAS_2', 'Non-Verbal SAS',
          'Non-Verbal Reasoning FIRST TEST std scores', 'Non-Verbal Reasoning SECOND TEST test std scores')
plotyorks('VRR_SAS_1', 'VRR_SAS_2', 'Verbal SAS',
          'Verbal ReasoningFIRST TEST std scores', 'Verbal Reasoning SECOND TEST std scores')
plotyorks('Tot_SAS_1', 'Tot_SAS_2', 'Total SAS',
          'Total FIRST TEST std scores', 'Total SECOND TEST std scores')

