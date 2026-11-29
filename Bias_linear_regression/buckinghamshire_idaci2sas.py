"""
Data is from children sitting the 11-plus test in Buckinghamshire covering three years.
2014 n=4174, 2015 n=4672, 2016 n=4551
TOTAL n=13,397.

Fields
Gender                                       M|F
Ethnic_Minor	                            ~10% "missing"
FSME	                                    Free School meal eligibility
KS2_score                                   Primary School final exam
CEM_Verbal, CEM_Maths, CEM_NonVerbal        μ=100,σ=15
Weighted CEM11plus                          (50% Verbal, 25% Maths, 25% NVR) μ=100,σ=13.6
IDACI score                                 To 3 decimal places.

- Data has already been cleaned to remove any rows with missing data.
- Values have been normalised with μ=100,σ=15
- Results from each subject have been age-adjusted which removes that from any model.
- FSM6 is only about 5% of the data, less than expected. Candidates entered for 11-plus are "self-selecting" so
  any models might differ slightly compared to a nationally representative sample.

"""

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib
import statsmodels.formula.api as smf
from time import sleep
# from scipy.stats import linregress
import matplotlib.pyplot as plt
matplotlib.use('Qt5Agg')

def std_class(df, col, col2, q=0.75):
    """
    :param df: A dataframe with a column which needs standardising μ=100,σ=15 and new col classifying pass/fail
    :param col: Name of column to standardise
    :param col: Name of new column containing True/False values
    :param q: Pass rate as quantile so 0.75 selects the top 25%.
    :return: The dataframe with modified column and extra column with classification.
    """
    mu = df[col].mean()
    sig = df[col].std()
    # Excel formula which works   =(M2-Q$2)/Q$1*15+100   M2 is existing SES_W, Q2 is mu, Q1 is sig.
    df[col] = (df[col] - mu) / sig * 15 + 100
    # print statement to just reassure.
    print(col,'rescaled with mean = ', df[col].mean(), 'stddev = ', df[col].std())
    qs = df[col].quantile(q=q)
    df[col2] = df[col].apply(lambda x: True if x >= qs else False)
    return df

# Create empty list of dataframes, fill with each year then concat together
listy = []
for y in ['2014', '2015', '2016']:
    print('Downloading data for', y, 'may be a while ...')
    csv = 'https://raw.githubusercontent.com/education-research/11-plus/main/Bias_linear_regression/data/bucks_'
    csv += y + '_sas2idaci.csv'
    tdf = pd.read_csv(csv)
    sleep(2)  # GitHub can get very stroppy if the client is too efficient!
    listy.append(tdf)

data = pd.concat(listy, ignore_index=True)

# Would not have bothered renaming columns if it wasn't for the idaci column name containing a space. Having
# decided to rename the columns to fix that, may as well make a few other improvements.
data.columns = ['Gender', 'Ethnicity', 'FSM6', 'KS2_score', 'Verbal', 'Maths', 'NonVerbal', 'Total', 'idaci']

# Print some basic info about the data
print('Total rows:', data.__len__())

for col in ['KS2_score', 'Verbal', 'Maths', 'NonVerbal', 'Total']:
    print(f'{col}:\tmean: {data[col].mean():.2f}\tstddev: {data[col].std():.2f}  \tSkew: {data[col].skew():.2f}')


# data.to_csv('output/buckinghamshire_sas2idaci.csv', index=False)


"""
 ______ _____ _______ 
|  ____|_   _|__   __|
| |__    | |    | |   
|  __|   | |    | |   
| |     _| |_   | |   
|_|    |_____|  |_|   
                      
               
"""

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


vals = pd.DataFrame()
for dep in ['KS2_score', 'Verbal', 'Maths', 'NonVerbal', 'Total']:
    # print(dep)
    v = fittest(data,dep, 'idaci')    # Could be combined in one-liner with next but this seems clearer.
    vals = pd.concat([vals, v], ignore_index=True)


vals.to_csv('output/buckinhghamshire_idaci2sas_line126.csv', index=False)

"""
 _____  _      ____ _______ 
|  __ \| |    / __ \__   __|
| |__) | |   | |  | | | |   
|  ___/| |   | |  | | | |   
| |    | |___| |__| | | |   
|_|    |______\____/  |_|   

From the last section, sqrt(idaci) turns out to be the best fit to these data. 
(This also reduces skew in the explanatory variable.)
"""

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['STIXGeneral'],
    'mathtext.fontset': 'stix',       # math symbols from STIX
    'mathtext.default': 'regular',    # make ALL math use the regular font
})


x_vars = {'Verbal': 'Verbal Reasoning', 'Maths': 'Maths', 'NonVerbal': 'Non-Verbal Reasoning'}

for dep in x_vars.keys():
    print('Plotting', dep, '=>', x_vars[dep])
    model = smf.ols(dep + ' ~ np.sqrt(idaci)', data=data).fit()
    # print(model.summary())
    a = model.params['np.sqrt(idaci)']
    b = model.params['Intercept']
    print(f'Best fitting model: {dep} = (sqrt(IDACI) · {a:.4f}) + {b:.4f}')

    g1 = sns.JointGrid(data=data, x='idaci', y=dep,
                       height=12,
                       ratio=8,
                       xlim=(0, 0.5), ylim=(60, 140)
                       )
    g1.plot_joint(sns.scatterplot, s=50, alpha=0.1)
    g1.plot_marginals(sns.kdeplot, fill=True)
    g1.set_axis_labels('Income Deprivation Affecting Children Index (IDACI)',
                       x_vars[dep] + ' Scores',fontsize=18)
    # g2.ax_joint.set_aspect(0.5)
    x_line = pd.DataFrame({'idaci': np.linspace(0.0, 0.5, 1000)})
    y_line = a * np.sqrt(x_line) + b
    g1.ax_joint.plot(x_line, y_line, color='green', linewidth=2)

    # Give it a label
    g1.ax_joint.text(0.35, 65, r'$\mathdefault{{y = {:.3f} \sqrt{{x}} + {:.3f} }}$'.format(a, b),
                     fontsize=18, color='green')
    # ensure x/y axes are equally scaled.
    # g2.ax_joint.set_aspect('equal')
    # tight margins.
    g1.figure.subplots_adjust(top=0.988, bottom=0.056, left=0.063, right=0.988, hspace=0.246, wspace=0.292)
    # save final figures.
    g1.figure.savefig('output/buckinghamshire_idaci2sas.py_167_' + dep + '.png', format='png', dpi=300)  # line numbers change!


"""
 _____ ____      _    _   _ ____  _____ ___  ____  __  __
|_   _|  _ \    / \  | \ | / ___||  ___/ _ \|  _ \|  \/  |
  | | | |_) |  / _ \ |  \| \___ \| |_ | | | | |_) | |\/| |
  | | |  _ <  / ___ \| |\  |___) |  _|| |_| |  _ <| |  | |
  |_| |_| \_\/_/   \_\_| \_|____/|_|   \___/|_| \_\_|  |_|

It is clear from above marginal plots that IDACI is highly skewed. This can create high leverage, hence taking 
square root is a better fit. 
To simplify going forwards, create a new explanatory variable sqrt(idaci).     
Check what this does to skew of the predictor with KDE plots. 

"""

# create new transformed predictor.
data['sqrt_idaci'] = data['idaci'].apply(lambda x: (np.sqrt(x)))

print(f'Skew of idaci:          {data.idaci.skew():.2f}')
print(f'Skew of sqrt_idaci:     {data['sqrt_idaci'].skew():.2f}')

fig = plt.figure(figsize=(10, 6))
fig.suptitle('Kernel Density Estimates illustrating reduction \nin skew from taking the square root of IDACI',
             fontsize=14, fontweight='bold', color='black', y=0.85)
lab1 = r'$idaci \quad \gamma = {{{:.2f}}}$'.format(data.idaci.skew())
kde = sns.kdeplot(x=data.idaci, bw_adjust=1.5, cut=2.5, fill=True, alpha=0.2, label=lab1)
lab2 = r'$ \sqrt{{idaci}} \quad \gamma = {{{:.2f}}}$'.format(data.sqrt_idaci.skew())
kde = sns.kdeplot(x=data.idaci.apply(np.sqrt), bw_adjust=1.5, cut=2.5, fill=True, alpha=0.2, label=lab2)
plt.legend()
lab3 = r'$idaci \quad or \quad \sqrt{{idaci}}$'
kde.set_xlabel(lab3)

kde.figure.subplots_adjust(top = 0.889, bottom = 0.11, left = 0.051, right = 0.985, hspace = 0.2, wspace = 0.2)
# save final figure.
kde.figure.savefig('output/buckinghamshire_idaci2sas_line154.png', format='png', dpi=300)  # line numbers change!


"""
 ____  _____       ____ _        _    ____ ____
|  _ \| ____|     / ___| |      / \  / ___/ ___|
| |_) |  _| _____| |   | |     / _ \ \___ \___ \
|  _ <| |__|_____| |___| |___ / ___ \ ___) |__) |
|_| \_\_____|     \____|_____/_/   \_\____/____/

Free School Meal eligibility is used as a proxy for SES disadvantage. Research (hardly surprisingly) finds that
proportionally fewer children from lower resourced backgrounds admitted to selective schools. Giving priority to 
FSM eligible candidates is not a sensible approach because this addresses the measure rather than the issue. 

What would happen to pass rates if the observed bias of sqrt(idaci) was corrected for to address the underlying
issue? 

For this part of the script, work with just the final Total score and ...  
# 1. Assume the test qualifies top 25%.
# 2. Work out pass rate for FSM (and non/FSM) 
# 3. Find best fit using sqrt(idaci) as explanatory variable. 
# 4. Adjust scores to counter this bias. 
# 5. Work out revised pass rates for FSM (and non/FSM)

"""

# 1. Assume the test qualifies top 25%.
# Normalise the Total scores (μ=100,σ=15) and create a pass column.
data = std_class(data, 'Total', 'Total_pass')

# 2. Work out pass rate for FSM (and non/FSM)
# Create a contingency table based on FSM6 × pass
table = pd.crosstab(index=data['FSM6'], columns=data['Total_pass'],normalize='index')

# print('FSM6 pass rate (no adjustment for IDACI) = {0:.2f}% .' .format(table.loc[True, True] * 100))
# print('Non-FSM6 pass rate (no adjustment for IDACI) = {0:.2f}% .' .format(table.loc[False, True] * 100))

# 3. Find best fit using sqrt(idaci) as explanatory variable.
model = smf.ols('Total ~ sqrt_idaci', data=data).fit()
# print(model.summary())
a = model.params['sqrt_idaci']
b = model.params['Intercept']
print(f'Best fitting model: SES Total = (sqrt(IDACI) · {a:.4f}) + {b:.4f}')

g1 = sns.JointGrid(data=data, x='sqrt_idaci', y='Total',
                   height=12,
                   ratio=8,
                   xlim=(0.05, 0.75), ylim=(60, 140)
                   )
g1.plot_joint(sns.scatterplot, s=50, alpha=0.1)
g1.plot_marginals(sns.kdeplot, fill=True)
g1.set_axis_labels('SQUARE ROOT of Income Deprivation Affecting Children Index (IDACI)',
                   'Final Total scores', fontsize=18)
# g2.ax_joint.set_aspect(0.5)
x_line = pd.DataFrame({'sqrt_idaci': np.linspace(0.0, 0.75, 1000)})
y_line = a * x_line + b
g1.ax_joint.plot(x_line, y_line, color='green', linewidth=2)

# Give it a label
g1.ax_joint.text(0.35, 98, r'$\mathdefault{{y = {:.3f} \sqrt{{x}} + {:.3f} }}$'.format(a, b),
                 rotation=-17,  # Confession! Hard coded to fit these data rather than calculated.
                 rotation_mode='anchor',
                 ha='center',
                 va='bottom',
                 fontsize=18, color='green')

# ensure x/y axes are equally scaled.
# g2.ax_joint.set_aspect('equal')
# tight margins.
g1.figure.subplots_adjust(top=0.988, bottom=0.056, left=0.063, right=0.988, hspace=0.246, wspace=0.188)
# save final figure.
g1.figure.savefig('output/buckinghamshire_idaci2sas.py_291.png', format='png', dpi=300)  # line numbers change!

# 4. Adjust scores to counter this bias.
# Create bias as a new column. (Easier to validate this script elsewhere - eg Excel.)
data['bias'] = a * data['sqrt_idaci']

# Alpha is inversely proportional to root(idaci)so need to remove this from the scores.
data['SES_Weighted'] = data.Total - data.bias
# ... and normalise/work out pass/fail
data = std_class(data, 'SES_Weighted', 'SESW_pass')

# 5. Work out revised pass rates for FSM (and non/FSM)
# 'table' still contains the contingency table based on FSM6 × pass
# create w_table and print out results of both (because I forgot what it was like before!)

w_table = pd.crosstab(index=data['FSM6'], columns=data['SESW_pass'],normalize='index')
# print before and after results.

print('FSM6 pass rate (no adjustment for IDACI) = {0:.2f}%.' .format(table.loc[True, True] * 100))
print('Non-FSM6 pass rate (no adjustment for IDACI) = {0:.2f}%.' .format(table.loc[False, True] * 100))
print('After adjusting for observed bias in IDACI')
print('FSM6 pass rate after adjustment for IDACI = {0:.2f}%.' .format(w_table.loc[True, True] * 100))
print('Non-FSM6 pass rate after adjustment for IDACI = {0:.2f}%.' .format(w_table.loc[False, True] * 100))

# Write final dataframe to csv.
data.to_csv('output/buckinghamshire_idaci2ses.csv', index=False)
#table.to_csv('data/c_table_initial.csv', index=False)
#w_table.to_csv('data/c_table_SESTotal.csv', index=False)

dicty = {}
for p in ['Total_pass', 'SESW_pass']:
    table = pd.crosstab(index=data['FSM6'], columns=data[p])
    table.columns = ['Fail', 'Pass']
    table = table.T
    table.columns = ['non-FSM', 'FSM']
    table = table.T
    table = table.reset_index()
    table['passrate'] = table.Pass / (table.Pass + table.Fail)
    dicty[p] = table

with pd.ExcelWriter('output/buckinghamshire_idaci2sas_contingency.xlsx') as writer:
    for p, dataframe in dicty.items():
        print(p)
        print(dataframe)
        dataframe.to_excel(writer, sheet_name=p, index=False)


# Final plot shows what difference was made to results by adjusting for (root) IDACI.
# sns.violin will assign the first hue it finds first. Sort FSM6 to start with False
data = data.sort_values(by=['FSM6'], ascending=True, ignore_index=True)

fig, axs = plt.subplots(nrows=2, sharex=True, figsize=(12, 5), dpi=300)
sns.violinplot(data, x='Total', hue='FSM6', split=True, saturation=0.75, fill=True, inner=None, ax=axs[0])
sns.violinplot(data, x='SES_Weighted', hue='FSM6', split=True, saturation=0.75, fill=True, inner=None, ax=axs[1])

axs[1].legend().remove()
axs[0].legend(ncol=1, title='FSM6', loc='upper left', fontsize=8)

axs[0].set_ylabel('non-adjusted', labelpad=1, fontsize=20)
axs[1].set_ylabel('SES adjusted', labelpad=1, fontsize=20)

axs[0].set_xlabel('', labelpad=1, fontsize=1)
axs[1].set_xlabel('', labelpad=1, fontsize=1)

plt.subplots_adjust(top=0.97, bottom=0.075, left=0.042, right=0.987)
axs[0].axvline(x=110, color='blue', linestyle='dotted', linewidth=1)
axs[1].axvline(x=110, color='blue', linestyle='dotted', linewidth=1)

fig.savefig('output/buckinghamshire_idaci2sas-v2.line_358.png', dpi=300)


