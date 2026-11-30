"""
This creates a random bivariate distribution and uses it to empirically estimate the proportion of
candidates who would be misclassified by a test. All parameters are adjustable but the starting point

Coe et al (2008) proposes the 11-pus validity should be based on its ability to predict GCSE results.
The grammar schools prevent test data being used to determine the validity of the test. Coe et al say
that at best there is a 0.7 correlation between tests taken at age 10 and 16.
"Evidence on the effects of selective educational system"
https://www.suttontrust.com/wp-content/uploads/2019/12/SuttonTrustFullReportFinal-1.pdf.

The validity can be estimated by generating random bivariate data with 0.7 correlation, working out where a
25% pass rate would fall and empirically counting the number of candidates incorrectly classified. (Coe et al
lowered the pass mark to 29% in their Figure 1 which increases mis-classifications. Tut tut!)

"""

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

# Set random seed so it plots the same "random" figure each time. (Comment out next line for some variety.)
np.random.seed(131)

"""
 ____ _______      __     _____  _____       _______ ______ 
|  _ \_   _\ \    / /\   |  __ \|_   _|   /\|__   __|  ____|
| |_) || |  \ \  / /  \  | |__) | | |    /  \  | |  | |__   
|  _ < | |   \ \/ / /\ \ |  _  /  | |   / /\ \ | |  |  __|  
| |_) || |_   \  / ____ \| | \ \ _| |_ / ____ \| |  | |____ 
|____/_____|   \/_/    \_\_|  \_\_____/_/    \_\_|  |______|
Create a bivariate distribution based on provided pararmeters
"""


def binorm(n, tmin, tmax, v):
    """
    :param n:       sample size
    :param tmin:    "target" min. below this values are reduced by cubic root.
    :param tmax:    "target" max. above this values are reduced by cubic root.
    :param v:       validity of x to predict y
    :return: dataframe with two columns containing a bivariate distribution.
    A true normal distribution extends to infinity in both directions. In practice there are limits! The
    tmin/tmax provide a "roll-off" function so the bivariate distribution is more real-world.
    """
    cov = np.array([[1, v], [v, 1]])
    pts = np.random.multivariate_normal([0, 0], cov, size=n)

    print('check mean values should be close to zero', pts.mean(axis=0))
    print('check covariance matrix:\n', np.cov(pts.T))
    print('check the correlation coefficient is close to wanted value:', np.corrcoef(pts.T)[0, 1])

    # put numpy array into Pandas dataframe
    dfx = pd.DataFrame(data=pts, columns=['X', 'Y'])
    # This section takes cubic root of any values beyond 2σ. Doesn't change the quantiles but makes graphs look nicer
    for c in dfx.columns:
        print('truncating', c)
        print('before min max values are', dfx[c].min(), dfx[c].max())
        dfx[c] = dfx[c].apply(lambda x: x if x > -2 else -2 + ((x + 2) ** 1/3))
        dfx[c] = dfx[c].apply(lambda x: x if x < +2 else +2 + ((x - 2) ** 1/3))
        print('after min max values are', dfx[c].min(), dfx[c].max(), '\n')
    return dfx

validity = 0.7
df = binorm(1000, -2, +2, validity)

"""
  _____  _____          _      ______ 
 / ____|/ ____|   /\   | |    |  ____|
| (___ | |       /  \  | |    | |__   
 \___ \| |      / /\ \ | |    |  __|  
 ____) | |____ / ____ \| |____| |____ 
|_____/ \_____/_/    \_\______|______|

The bivariate created but above function gives two distributions measured in standard deviations ranging 
about ±2.5. The following parameters set the mean and standard deviation of 11-plus and GCSE Attainment 8                                      
"""

xmu = 100               # mean value of X           (as per 11+)
xstd = 15               # standard deviation of X   (as per 11+)
ymu = 50                # mean value of Y           (as per GCSE)
ystd = 20               # standard deviation of Y   (as per GCSE)

# create a new "scaled" dataframe retaining the unscaled version
dfs = pd.DataFrame()
dfs['X'] = df['X'] * xstd + xmu
dfs['Y'] = df['Y'] * ystd + ymu

# preview what both look like. The only visible difference should be the axes scaling
g1 = sns.jointplot(data=df, x='X', y='Y', color='#4CB391', marginal_ticks=True)
g2 = sns.jointplot(data=dfs, x='X', y='Y', color='#4CB391', marginal_ticks=True)

"""
 _____  _      ____ _______ 
|  __ \| |    / __ \__   __|
| |__) | |   | |  | | | |   
|  ___/| |   | |  | | | |   
| |    | |___| |__| | | |   
|_|    |______\____/  |_|   

This function also calculates the quantiles in each quadrant used to annotate the plot. 
Created as a function so it can be called with different values (although the "requirements" were really fixed
with validity=0.7 and pass rate 25% (expressed as the 75th percentile). 
"""

def plot_class(xl, yl, p, v):
    """
    :param xl:  x-axis label
    :param yl:  y-axis label
    :param p:   "pass rate" NB needs to be the 75th percentile for a 25% pass rate.
    :param v:   validity (float). This needs to match the value used to create bivariate dataset.
    :return:    nowt!
    """
    xq = dfs['X'].quantile(q=p)
    yq = dfs['Y'].quantile(q=p)
    print('debug xq and yq are', xq, yq)
    n = dfs.__len__()
    tp = dfs.loc[(dfs['X'] >= xq) & (dfs['Y'] >= yq)].__len__() * 100 / n
    tn = dfs.loc[(dfs['X'] <  xq) & (dfs['Y'] <  yq)].__len__() * 100 / n
    fp = dfs.loc[(dfs['X'] >= xq) & (dfs['Y'] <  yq)].__len__() * 100 / n
    fn = dfs.loc[(dfs['X'] <  xq) & (dfs['Y'] >= yq)].__len__() * 100 / n
    tp = 'True positive\n(' + str(tp) + '%)'
    tn = 'True negative\n(' + str(tn) + '%)'
    fp = 'False positive\n(' + str(fp) + '%)'
    fn = 'False negative\n(' + str(fn) + '%)'
    # plot with seaborn
    g3 = sns.jointplot(data=dfs, x='X', y='Y', color='#4CB391', marginal_ticks=True, height=10,
                       xlim=(60, 140), ylim=(0, 100))
    plt.plot([60, 138.5], [0, 100], color='red', linewidth=1)
    g3.refline(x=xq, y=yq, color='black', dashes=(2, 1), linewidth=0.75)
    g3.figure.text(0.65, 0.75, tp, fontsize=14)
    g3.figure.text(0.15, 0.15, tn, fontsize=14)
    g3.figure.text(0.65, 0.15, fp, fontsize=14)
    g3.figure.text(0.15, 0.75, fn, fontsize=14)
    plt.xlabel(xl, fontsize=14)
    plt.ylabel(yl, fontsize=14)
    plt.suptitle('Predictive validity at ' + str(v) + ' correlation', y=0.1, fontsize=18)
    g3.figure.savefig('output/classification_accuracy.py_line136.png', format='png', dpi=300)


plot_class('11-plus score', 'GCSE 8 aggregate scores (final school exams at age 16)', 0.75, validity)
