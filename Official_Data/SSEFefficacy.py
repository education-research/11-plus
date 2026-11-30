"""
In 2016 the government announced the Selective Schools Expansion Fund promising that selective schools could
only receive this funding to expand if they admitted more children in receipt of free school meals.
How well did they do?

Uses plotly which is hard to develop in text based development environment because you can't see what is happening
until the plot is completed.
"""

import pandas as pd
import plotly.express as px
from plotly.offline import plot
import plotly.io as pio
import plotly.graph_objects as go
#import matplotlib
#matplotlib.use('Qt5Agg')

csv = 'https://raw.githubusercontent.com/education-research/11-plus/main/Official_Data/data/SSEF_efficacy.csv'
ssef = pd.read_csv(csv)  

fig = px.scatter(ssef, x='Total Children Admitted',
                 y='Disadvantaged Children Admitted', color='School Name',
                 hover_data=['Category'],
                 size='Percent Disadvantaged',
                 size_max=28,
                 )

"""
# originally ... 
fig = px.scatter(ssef, x='Total Children Admitted',
                 y='Disadvantaged Children Admitted', color='School Name',
                 trendline='ols', hover_data=['Category'],
                 size='Percent Disadvantaged',
                 size_max=28,
                 )

"""


# add a line from (0,0) to (240, 88.56) which describes y = 0.271x (or 27.1%)
fig.add_trace(
    go.Scatter(x=[0, 240],
               y=[0, 65.04],
               mode='lines', line=go.scatter.Line(color='limegreen', dash='longdash'),
               showlegend=False)
)

# set the axes (xlim={90,240}, ylim={0,45})
fig.update_layout(xaxis=dict(range=(90, 240), constrain='domain'),
                  yaxis=dict(range=(0, 45), constrain='domain')
                  )

# put the legend inside top right as there is space on this plot
fig.update_layout(legend=dict(
    yanchor='top', y=0.99,
    xanchor='right', x=1
))

# Add an arrow callout pointing to national average trendline and  label this 'national average'!

fig.add_annotation(x=140, y=37.94, xref='x', yref='y', text='National average 27.1% PP',
                   showarrow=True, font=dict(size=16, color="#ffffff"),
                   align="center", arrowhead=2, arrowsize=1, arrowwidth=2, arrowcolor="#636363",
                   # connectionstyle="arc3,rad=0.3",  # nice try! not implemented in plotly express :-(
                   ax=-200, ay=0,
                   bordercolor="#c7c7c7", borderwidth=2, borderpad=4, bgcolor="#ff7f0e", opacity=0.8
                   )

title = 'Disadvantaged students plotted against total school places, before and after SSEF'
fig.update_layout(title_text=title,
                  title_font_size=30)

fig.write_html('output/SSEFefficacy.html', auto_open=True)
