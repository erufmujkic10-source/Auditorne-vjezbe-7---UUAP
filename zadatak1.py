import pandas as pd

df = pd.read_csv("imdb_top_1000.csv")

print(df.shape)
print(df.columns)
print(df.head())

print(df. info())
print(df.describe())

print(df["Runtime"].head())



df["Director"].value_counts().head(10)

nolan = df[df["Director"] == "Cristopher Nolan"]
print(nolan["IMDB_Rating"].mean())

francis = df[df["Director"] == "Francis Ford Coppola"]
print(francis["IMDB_Rating"].mean())

giuseppe = df[df["Director"] == "Guiseppe Tornatore"]
print(giuseppe["IMDB_Rating"].mean())




