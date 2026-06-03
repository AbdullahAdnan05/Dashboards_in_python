import pandas as pd
from pandas_datareader import wb

df = wb.get_indicators()[['id','name']]
# df = df[df.name == 'Individuals using the Internet (%	of population)']
# print(df)

df = df[df['name'].str.contains("CO2 emission", case=False, na=False)]
print(df)