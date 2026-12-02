import pandas as pd

df = pd.read_csv("imdb_top_1000.csv")

print(df.shape)
print(df.columns)
print(df.head())

print(df. info())
print(df.describe())

print(df["Runtime"].head())

all_stars = pd.concat([df["Star1"], df["Star2"],
                       df["Star3"], df["Star4"]])

print(all_stars.value_counts().head(10))

