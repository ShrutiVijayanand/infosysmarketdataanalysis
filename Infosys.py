#Infosys market  data analysis-2019-20
import pandas as pd
#pip install plotly
import plotly.express as px

df=pd.read_csv('INFOSYS.csv')

fig=px.scatter(df,x='DATE',y='VALUE',title='Market Price Analysis 2025-2026')
fig.show()

fig=px.scatter(df,x='DATE',y='VALUE',title='Market Price Analysis 2025-2026')
fig.show()









