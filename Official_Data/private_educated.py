"""
This script explores the (unsurprising) inverse relationship between children entering grammar schools in Y7 for
whom the DfE doesn't have primary school information. Some of these *could* be from inward migration, but it is a
safe assumption that most have come from private schools.
"""

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib
import statsmodels.formula.api as smf
matplotlib.use('Qt5Agg')

# Data on Y7 FSM @ school level provided by DfE
xl = 'https://raw.githubusercontent.com/education-research/11-plus/main/Official_Data/data/DfE_FOI_2026_0089989.xlsx'
df = pd.read_excel(xl, sheet_name='Year 7 entrants', skiprows=4)

df.columns = ['Academic_Year', 'urn', 'School_Name', 'Prep_School']

# Select just the current year
df = df.loc[(df.Academic_Year == 202526)]

# Don't recall ever finding any part-time students but might as well check.
spcols = ['time_period', 'urn', 'school_name', 'admissions_policy', 'part-time female Year group 7',
          'full-time female Year group 7', 'part-time male Year group 7', 'full-time male Year group 7',
          '% of pupils known to be eligible for free school meals (Performance Tables)',
          'Number of pupils (used for FSM calculation in Performance Tables)',
          'number of pupils known to be eligible for free school meals (Performance Tables)']

csv = 'https://raw.githubusercontent.com/education-research/11-plus/main/Official_Data/data/SPC_2026.csv.xz'
spc= pd.read_csv(csv, usecols=spcols)
df_all = pd.merge(df, spc, on='urn', how='inner')

# All the SPC numeric fields are type object because DfE always ensure some dodgy character is included.
# Rather than convert the part-time "numbers" to numbers to just delete them do it in one hit.
for c in ['part-time female Year group 7' , 'part-time male Year group 7']:
    if df_all[c].unique()[0] == '0':
        print('No part time pupils found in column:', c)
        df_all.drop(columns=[c], inplace=True)

# column name dictionary.
cdict = {'full-time female Year group 7': 'Y7female',
         'full-time male Year group 7': 'Y7male',
         '% of pupils known to be eligible for free school meals (Performance Tables)': 'pctFSM',
         'Number of pupils (used for FSM calculation in Performance Tables)': 'FSM_roll',
         'number of pupils known to be eligible for free school meals (Performance Tables)': 'FSM_num',
         }

for c in cdict.keys():
    print('Convert to numeric and rename column', c, '=>', cdict[c])
    df_all[c] = pd.to_numeric(df_all[c], errors='coerce')

df_all.rename(columns=cdict, inplace=True)

df_all['Y7roll'] = df_all.Y7female + df_all.Y7male
df_all['pctPrep'] = df_all.Prep_School / df_all.Y7roll * 100
df_all.sort_values(by='pctPrep', ascending=False, inplace=True)

tot_pct_prep = 100 * df_all.Prep_School.sum() / df_all.Y7roll.sum()
tot_pct_fsm  = 100 * df_all.FSM_num.sum() / df_all.FSM_roll.sum()
# Figures don't agree with Cribb et al. (2013) ! Things have changed maybe?

print(f'Total proportion admitted from outside state sector: {tot_pct_prep:.3f}%')
print(f'Total proportion FSM admitted: {tot_pct_fsm:.3f}%')
print('Total children in Y7 of 2025/26 cohort is', df_all.Y7roll.sum())

# df_all.to_csv('output/prep_props.csv', index=False)


"""
 ______ _____ _______ 
|  ____|_   _|__   __|
| |__    | |    | |   
|  __|   | |    | |   
| |     _| |_   | |   
|_|    |_____|  |_|   
                      
Try a few different models to see which fits the best.                
"""

models = {'ln(x)':      'pctFSM ~ np.log(pctPrep)',
          'x (linear)': 'pctFSM ~ pctPrep',
          'exp model':  'np.log(pctFSM) ~ pctPrep',
          'sqrt(x)':    'pctFSM ~ np.sqrt(pctPrep)',
          'x²':         'pctFSM ~ I(pctPrep**2)',
}

for name, formula in models.items():
    m = smf.ols(formula, data=df_all).fit()
    print(f'{name:12s}  R² = {m.rsquared:.4f}')

# Exponential model is best fit to these data.

# Re-fit: ln(y) = a·x + b  →  y = exp(a·x + b)
model = smf.ols('np.log(pctFSM) ~ pctPrep', data=df_all).fit()
# print(model.summary())

a = model.params['pctPrep']
b = model.params['Intercept']
print(f'Best fitting model: y = exp({a:.4f}·x + {b:.4f})')

"""
 _____  _      ____ _______ 
|  __ \| |    / __ \__   __|
| |__) | |   | |  | | | |   
|  ___/| |   | |  | | | |   
| |    | |___| |__| | | |   
|_|    |______\____/  |_|   

There is an interesting but not really surprising inverse relationship between %FSM and %children_from_prep_schools

"""

# Quick check that our calculated %FSM (which means the overall rate is correctly weighted) matches the DfE's
# This should be the most boring possible scatter plot ...
# Calculate %FSM for each individual school anda compare to DfE's

g2 = sns.JointGrid(data=df_all, x='pctFSM', y=100 * df_all.FSM_num / df_all.FSM_roll , ratio=8,
                   xlim=(0, 30), ylim=(0, 30))
g2.plot_joint(sns.scatterplot, s=150, alpha=0.3)
g2.plot_marginals(sns.kdeplot, fill=True)
g2.set_axis_labels('DfE % FSM per school', 'Double checked % FSM per school',fontsize=14)
g2.ax_joint.set_aspect('equal')


# Create the JointGrid object
g = sns.JointGrid(data=df_all, x='pctPrep', y='pctFSM', ratio=8, height=8,
                  xlim=(0, 30), ylim=(0, 31))

# Plot the scatter plot in the center (joint). Make points larger with 30% opacity.
g.plot_joint(sns.scatterplot, s=150, alpha=0.3)

# Plot the KDE distributions on the margins
g.plot_marginals(sns.kdeplot, fill=True)

x_grid = pd.DataFrame({'pctPrep': np.linspace(0.1, 30, 299)})
pred = model.get_prediction(x_grid)
y_hat = np.exp(pred.predicted_mean)

# Plot the best fit
g.ax_joint.plot(x_grid.pctPrep, y_hat, color='green', linewidth=2)

# Give it a label
# lab = 'y = -5.054 ln(x) + 17.54\n(R-square ~0.31)'
# print(f'y = exp({a:.4f}·x + {b:.4f})')
eq = f'$y = e^{{{a:.3f}x + {b:.3f}}}$\n$R^2 = {model.rsquared:.3f}$'

g.ax_joint.text(0.95, 0.95, eq,
                transform=g.ax_joint.transAxes,
                ha="right", va="top", fontsize=18)

g.set_axis_labels('Percent admitted from outside state sector',
                  'Percent admitted in receipt of Free School Meals',
                  fontsize=16)

# ensure x/y axes are equally scaled.
g.ax_joint.set_aspect('equal')
w = 0.03 # fine tune side margins.
# g.figure.subplots_adjust(top=1.0, bottom=0.045, left=0.07 + w, right=0.98 - w)
g.figure.savefig('output/private_educated_line162.png', format='png', dpi=300)

