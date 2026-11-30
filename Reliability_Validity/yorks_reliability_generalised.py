"""
This generalises the reliability of a test for any length of test using Spearman Brown prophesy formula
Using results from yorks_occasions_reliability.py, it plots three different tests on same x-axis
(One of the tests is the total score from the other two)

"""

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Qt5Agg')

# Write this function to plot the Spearman Brown prophecy
def plotcurve(l, r, lab, col):
    """
    Plots the Spearman Brown prophecy equation. This uses n to define the *ratio* of new test relative to old
    For example if the reference test has 80 questions and we want the reliability of a 50 question test n = 50/80
    :param l: number of "items". NB we eventually want to make this the length of the test in minutes hence "l"
    :param r: reliabiity of the test
    :param lab: label of the test
    :param col: the colour to use for this iteration of the plot
    :return:
    """
    # As we use l/x a lot, create that as an array. This is more efficient code so 0.00000001 secs faster but
    # easier to read the SB formula
    n = x / l
    plt.plot(x, n * r / (1 + (n - 1) * r) , label=lab, color=col)
    ax.set_xlim(0, 160)
    ax.set_ylim(0, 1)
    # vline worked as wanted but xline extended whole width!
    # ax.axvline(x=n, ymin=0, ymax=R, color='blue', linestyle='dotted', linewidth=1)
    # ax.axhline(y=R, xmin=0, xmax=n, color='blue', linestyle='dotted', linewidth=1)
    ax.plot((0, l), (r, r), color=col, linestyle='dotted', linewidth=1)  # vline
    ax.plot((l, l), (r, 0), color=col, linestyle='dotted', linewidth=1)  # hline
    # ax.plot((0, l), (r, r), linestyle='dotted', linewidth=1)  # vline
    # ax.plot((l, l), (r, 0), linestyle='dotted', linewidth=1)  # hline


# set up the plotting area ...
x = np.arange(0.01, 161, 0.01)
fig, ax = plt.subplots(figsize=(16, 8))

fsize = 18
# Start with non-verbal reasoning
time=40             # value comes from yorks_occasion_reliability.py
rho= 0.8753         # value comes from yorks_occasion_reliability.py
lbl = 'Non-Verbal'
cl = 'orange'
plotcurve(time, rho, lbl, cl)
annot = lbl + ': ρ=' + str(rho) + ' @ t=' + str(time) + ' min'
# xy values need manually adjusting (which is why this code isn't in a function.)
ax.annotate(annot, xy=(40, 0.74), fontsize=fsize,
            bbox=dict(boxstyle='round', facecolor='white', edgecolor=cl))


# Verbal Reasoning
time=50             # value comes from yorks_occasion_reliability.py
rho= 0.9228         # value comes from yorks_occasion_reliability.py
lbl = 'Verbal Reasoning'
cl = 'blue'
plotcurve(time, rho, lbl, cl)
annot = lbl + ': ρ=' + str(rho) + ' @ t=' + str(time) + ' min'
# xy values need manually adjusting (which is why this code isn't in a function.)
ax.annotate(annot, xy=(50, 0.8), fontsize=fsize,
            bbox=dict(boxstyle='round', facecolor='white', edgecolor=cl))

# Total test
time=90             # value comes from yorks_occasion_reliability.py
rho= 0.9573         # value comes from yorks_occasion_reliability.py
lbl = 'Total test'
cl = 'green'
plotcurve(time, rho, lbl, cl)
annot = lbl + ': ρ=' + str(rho) + ' @ t=' + str(time) + ' min'
# xy values need manually adjusting (which is why this code isn't in a function.)
ax.annotate(annot, xy=(90, 0.84), fontsize=fsize,
            bbox=dict(boxstyle='round', facecolor='white', edgecolor=cl))


# Tweak aesthetics and save.
# fig.suptitle('Verbal Reasoning: n=80, ρ=0.923\nNon-Verbal Reasoning: n=75, ρ=0.875', y=0.95)
ax.set_xlim(0, 130)
ax.set_ylim(0, 1)
plt.xlabel('Length of test in minutes', fontsize=fsize)
plt.ylabel('reliability (ρ)', fontsize=fsize)
# fig.gca().invert_xaxis()   # Will flip the x-axis

ax.set_title('Reliability as function of test duration (SAS scores)',
             fontsize=fsize + 4, fontweight='bold', color='black')

# plt.legend(loc='lower right')
plt.subplots_adjust(top=0.942, bottom=0.085, left=0.048, right=0.971, hspace=0.2, wspace=0.2)
fig.savefig('output/yorks_reliability_generalised_line93.png', dpi=300)

# An earlier version of this script used the number of test items rather than duration.
# This section recreates the by test item version
del fig, ax

fig, ax = plt.subplots(figsize=(16, 9))

# then use the function to draw the plots ...
plotcurve(80, 0.9228, 'verbal', 'blue')
plotcurve(75, 0.8753, 'non-verbal', 'orange')
plotcurve(155, 0.9696, 'total', 'green')

# then add some annotations ...
ax.annotate('Non-Verbal: ρ=0.8753 @ 75 items', xy=(2, 0.8753),
            bbox=dict(boxstyle='round', facecolor='white', edgecolor='orange'))

ax.annotate('Verbal Reasoning: ρ=0.9228 @ 80 items', xy=(2, 0.9228),
            bbox=dict(boxstyle='round', facecolor='white', edgecolor='blue'))

ax.annotate('Total test: ρ=0.9696 @ 155 items', xy=(2, 0.9696),
            bbox=dict(boxstyle='round', facecolor='white', edgecolor='green'))


# Tweak aesthetics and save.
# fig.suptitle('Verbal Reasoning: n=80, ρ=0.923\nNon-Verbal Reasoning: n=75, ρ=0.875', y=0.95)
# ax.set_xlim(0, 130)
ax.set_ylim(0, 1)
plt.xlabel('Number of questions')
plt.ylabel('reliability (ρ)')
# fig.gca().invert_xaxis()   # Will flip the x-axis

ax.set_title('Reliability as function of number of test items',
             fontsize=12, fontweight='bold', color='black')

# plt.legend(loc='lower right')
plt.subplots_adjust(top=0.959, bottom=0.065, left=0.041, right=0.982, hspace=0.2, wspace=0.2)
fig.savefig('output/yorks_reliability_generalised_130.png', dpi=300)
