"""
Times Parent Power declares itself the definitive source for information about which schools are best.
https://www.thetimes.com/best-schools-league-table

This code worked in Oct 2025 but URLs tag names and format of data may arbitrarily change so zero guarantee
it will work tomorrow. Here are some pointers.

Have not checked out these other API links.
Top state secondary schools:
https://dlv.tnl-parent-power.gcpp.io/2024?filterId=the-top-state-secondary-schools 
This tag contains all the data in json format
<tbody class="pp-main-table-2023__table--content-group pp-main-table-2024__table--content-group">

Top comprehensive and partial comps:
https://dlv.tnl-parent-power.gcpp.io/2024?filterId=the-top-state-secondary-comprehensive-schools 

Top state comps:
https://dlv.tnl-parent-power.gcpp.io/2024?filterId=the-top-state-secondary-selective-schools

Top 50 sixth forms:
https://dlv.tnl-parent-power.gcpp.io/2024?filterId=the-top-75-sixth-form-colleges


"""

import pandas as pd
from urllib import request
from bs4 import BeautifulSoup
import numpy as np

# The API URL is the year but 2022 returns 404 error. Suspect the API was created in 2023. The table class name
# is hard coded to 2023. Changing the range here might work in future years ... then again it might not.
# numpy arange() always catches me out. stop:2026 will stop at 2025. (Updating this code probably shortly before
# the 2026 results are published.)

for yi in np.arange(2023, 2026, 1):
    y = str(yi)
    print('processing year', y, end='')
    # url = 'https://dlv.tnl-parent-power.gcpp.io/2024?filterId=the-top-state-secondary-schools'
    url = 'https://dlv.tnl-parent-power.gcpp.io/' + y + '?filterId=the-top-state-secondary-schools'
    html = request.urlopen(url).read()
    soup2 = BeautifulSoup(html, 'html.parser')
    # soup2 contains the whole page. This returns the specific table with headers
    table = soup2.find_all('table', class_='pp-main-table-2023__table')
    # print(table)
    # table = soup2.find_all('table')  # also seems to work without specifying the class
    # https://stackoverflow.com/questions/50633050/scrape-tables-into-dataframe-with-beautifulsoup#56510975

    # from io import StringIO
    # pd.read_html(StringIO(str(table)[0]))

    df = pd.read_html(str(table))[0]
    print('Ignore the warning until it stops being a warning!\n')

    # Table headers end up in the last row so lose that row.
    df = df.head(df.__len__() - 2)
    # Add the headings used by PP (with gaps removed!)
    df.columns = ['Rank', 'School', 'Town', 'Type', 'A-level(%A*)', 'A-level(% A*/A)', 'A-level(%A*/B)',
                  'A-level_rank', 'GCSE_(%9/8/7)', 'GCSE_rank', 'blank1', 'blank2']

    # Col 10 is a gender icon which is blank. Col 11 is also blank. Remove both.
    df = df.drop(df.columns[[10, 11]], axis=1)

    # Every other row is blank (nan) so remove.
    df = df.dropna()
    # df = df.reset_index()
    # Parent Power uses a fancy single quote. To link to DfE will probably be semi-manual so may as well remove.
    df['School'] = df.School.str.replace("’", "'")
    df['Town'] = df.Town.str.replace("’", "'")

    # The rank colums include equal signs '=' breaking what would otherwise be a nice integer field :-/
    for r in ['A-level_rank', 'GCSE_rank']:
        # print(r)
        df[r] = df[r].str.replace("=", "")
        df[r] = pd.to_numeric(df[r], errors='coerce').fillna(0).astype(np.int64)

    df = df.sort_values('GCSE_rank')

    # The Rank field is a mess because it contains multiple values and breaks Excel. Wrap some quotes around it
    df['Rank'] = df['Rank'].map(lambda x: f'"{x}"')

    # Type column is string either: Selective (100%), Partially selective (xx%), or Comprehensive.
    # I *could* write code to fix this, but it takes 30 seconds in Excel so ...
    df.to_csv('output/' + y + '_ParentPower.csv', index=False)



