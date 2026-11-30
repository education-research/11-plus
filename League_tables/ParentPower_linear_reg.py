"""
The Sunday Times newspaper annually publishes its "Parent Power league tables".
The "Top 400 state schools" was downloaded on 11/12/2024.
The school names don't match DfE GIAS so the data was matched manually in Excel and saved as:
ParentPowerCLEAN+GIAS.csv
Have retained all 400 records but 39 of these are non-English schools and 3 more which are missing data.
A further couple of highly dubious outliers are removed then linear regression:
TimesRating ~ KS2APS
Attainment8 ~ KS2APS

"""

import numpy as np
import pandas as pd
import datetime
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
# from matplotlib import pyplot
import matplotlib
matplotlib.use('Qt5Agg')

csv = 'https://raw.githubusercontent.com/education-research/11-plus/main/League_tables/data/ParentPowerCLEAN+GIAS.csv'
pp = pd.read_csv(csv)

# Drop some unwanted columns
cols = ['Rank', 'School', 'Type', 'A-level(%A*)', 'A-level(% A*/A)', 'A-level(%A*/B)', 'A-level_rank',
        'GCSE_rank', 'FINAL URL ']
pp = pp.drop(columns=cols)

# Give the columns nicer names!
cols = ['Town', 'Times_rating', 'School_Name', 'KS2score', 'Attain8']
pp.columns = cols

# remove 36 non-English and 3 with missing DfE data (values == 0)
print('Starting with', pp.__len__(), 'records')
pp = pp.loc[(pp.School_Name != 'not an English school')]
print('Removed non-English schools', pp.__len__(), 'records remaining')
pp = pp.loc[(pp.KS2score != 0)]
print('Removed schools missing DfE data', pp.__len__(), 'records remaining')

# Remove two clear outliers.
pp = pp.loc[(pp.School_Name != 'King David High School')]
pp = pp.loc[(pp.School_Name != 'Impington Village College')]


"""
 _____  ______ _____ _____  ______  _____ _____ _____ ____  _   _ 
|  __ \|  ____/ ____|  __ \|  ____|/ ____/ ____|_   _/ __ \| \ | |
| |__) | |__ | |  __| |__) | |__  | (___| (___   | || |  | |  \| |
|  _  /|  __|| | |_ |  _  /|  __|  \___ \\___ \  | || |  | | . ` |
| | \ \| |___| |__| | | \ \| |____ ____) |___) |_| || |__| | |\  |
|_|  \_\______\_____|_|  \_\______|_____/_____/|_____\____/|_| \_|

Calculate correlation and regression values.  

"""

# print correlation matrix.
corr = pp[['Times_rating','KS2score', 'Attain8']].corr()
print(corr)
corr.to_csv('output/ParentPower_linear_reg_line62.csv')

# Times_rating ~ KS2
lm = smf.ols(formula='Times_rating ~ KS2score', data=pp).fit()
print(lm.summary())

# A8 ~ KS2
lm = smf.ols(formula='Attain8 ~ KS2score', data=pp).fit()
print(lm.summary())


def fittest(df, d, p):
    """
    Try several different regression models to see which best fits the data.
    :param df: Data frame
    :param d: dependent/response variable
    :param p: predictor/explanatory variable
    :return: Dataframe with regression variables
    """
    print('\nDifferent models to explain ', d, 'as function of', p)
    mods = {'ln(x)':  d + ' ~ np.log(' + p + ')',
              'x (linear)': d + ' ~ ' + p,
              'exp model': 'np.log(' + d + ') ~ ' + p,
              'sqrt(x)': d + ' ~ np.sqrt(' + p + ')',
              'x²': d + ' ~ I(' + p + '**2)',
              }


    res = pd.DataFrame()
    for nom, form in mods.items():
        mod = smf.ols(form, data=df).fit()
        print(f'{nom:12s}  R² = {mod.rsquared:.4f}')

        col = pd.Series([form])  # Start with the formula
        col = pd.concat([col, pd.Series([mod.rsquared])], ignore_index=True)  # adds R²
        col = pd.concat([col, mod.params], ignore_index=True)  # adds both parameters (intercept first)
        col = pd.concat([col, mod.pvalues], ignore_index=True)  # adds both pvalues (intercept first)
        res = pd.concat([res, col.to_frame().T], ignore_index=True)

    res.columns = ['Formula', 'R-square', 'Intercept', 'coefficient', 'pval_Intercept', 'pval_coefficient']
    return res


# It seems unlikely that there would be a better fit than simple linear regression but since I wrote the above
# function for something less linear, may as well test all the possibilities.
vals = pd.DataFrame()
# 'Times_rating' ~ 'KS2score'
v = fittest(pp,'Times_rating', 'KS2score').sort_values(['R-square'], ascending=[False])
vals = pd.concat([vals, v], ignore_index=True)

# 'Attain8' ~ 'KS2score'
v = fittest(pp,'Attain8', 'KS2score').sort_values(['R-square'], ascending=[False])
vals = pd.concat([vals, v], ignore_index=True)

# 'Times_rating' ~ 'Attain8'  - a bit contrived perhaps ...
v = fittest(pp,'Times_rating', 'Attain8').sort_values(['R-square'], ascending=[False])
vals = pd.concat([vals, v], ignore_index=True)

vals.to_csv('output/ParentPower_linear_reg_line120.csv', index=False)
