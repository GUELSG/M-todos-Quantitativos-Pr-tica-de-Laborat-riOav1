import pandas as pd
import os
print(os.getcwd())
df = pd.read_excel("C:\Users\lucio\Downloads\analise-dados-main (1)\analise-dados-main\mercado\mercado.xlsx")
df.head()
print(df.head())

#df_rh = pd.read_excel("C:\Users\lucio\Downloads\analise-dados-main (1)\analise-dados-main\database\RH.xlsx")
