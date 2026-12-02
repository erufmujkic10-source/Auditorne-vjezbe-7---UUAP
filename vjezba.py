import pandas as pd

df = pd.read_csv("imdb_top_1000.csv")

print(df.shape)
print(df.columns)
print(df.head())

print(df. info())
print(df.describe())

print(df["Runtime"].head())

df["Runtime_min"] = df["Runtime"].str.replace(" min", "").astype(int)
print(df["Runtime_min"].head())

print(f"Prosječno trajanje: {df['Runtime_min'].mean():.1f} minuta")
print(f"Najkraći film:      {df['Runtime_min'].min()} minuta")
print(f"Najduži film:       {df['Runtime_min'].max()} minuta")

drame = df[df["Genre"].str.contains("Drama")]
print(f"Broj drama: {len(drame)} od {len(df)}")

top_drame = drame.sort_values("IMDB_Rating", ascending=False).head(10)
print(top_drame[["Series_Title", "Released_Year","IMDB_Rating"]])



drame = df[df["Genre"].str.contains("Drama")]
komedije = df[df["Genre"].str.contains("Comedy")]

print(f"Broj drama:  {len(drame)}")
print(f"Prosjek ocjena komedija: {komedije['IMDB_Rating'].mean():.2f}")

