import pandas as pd

df = pd.read_csv('performances.csv')

#Suppression lignes vides
df = df.dropna(how="any")

columns = df.columns.tolist()

#Suppression des espaces inutiles
for col in columns:
    print(col)
    print(df[col].unique())
    df[col] = df[col].astype(str).str.strip()
    print(df[col].unique())
    print('---------------------------------')


