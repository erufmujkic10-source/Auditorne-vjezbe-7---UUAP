import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("imdb_top_1000.csv")

top_directors = df["Director"].value_counts().head(10)

top_directors.plot(kind="barh", color="steelblue")
plt.title("Top 10 redatelja u IMDB Top 1000")
plt.xlabel("Broj filmova")
plt.ylabel("Redatelj")
plt.tight_layout()
plt.show()

print(df.shape)
print(df.columns)
print(df.head())

print(df.info())
print(df.describe())

print(df["Runtime"].head())

df["Runtime_min"] = pd.to_numeric(
    df["Runtime"].astype(str).str.replace("min", "", regex=False).str.strip(),
    errors="coerce",
)

dugi = df[df["Runtime_min"] > 150]
kratki = df[df["Runtime_min"] < 100]

print(f"Dugi:   {dugi['IMDB_Rating'].mean():.2f}")
print(f"Kratki: {kratki['IMDB_Rating'].mean():.2f}")
print(
    f'Filmovi duži od 150 minuta imaju prosječnu ocjenu {dugi["IMDB_Rating"].mean():.2f}, dok filmovi kraći od 100 minuta imaju prosječnu ocjenu {kratki["IMDB_Rating"].mean():.2f}. Duži filmovi su u prosjeku bolje ocijenjeni — ali to ne znači da dužina uzrokuje bolju ocjenu.'
)

cert_mean = (
    df.groupby("Certificate")["IMDB_Rating"].mean().sort_values(ascending=False)
)
najbolji_cert = cert_mean.index[0]
najlosiji_cert = cert_mean.index[-1]

print(cert_mean)
print(f"Najviši prosjek ({najbolji_cert}): {cert_mean.iloc[0]:.2f}")
print(f"Najniži prosjek ({najlosiji_cert}): {cert_mean.iloc[-1]:.2f}")
print(
    f'Certifikat {najbolji_cert} ima prosječnu ocjenu {cert_mean.iloc[0]:.2f}, dok certifikat {najlosiji_cert} ima prosječnu ocjenu {cert_mean.iloc[-1]:.2f}. Filmovi s certifikatom {najbolji_cert} su u prosjeku bolje ocijenjeni — ali to ne znači da certifikat uzrokuje bolju ocjenu.'
)

df["Gross_clean"] = pd.to_numeric(
    df["Gross"].astype(str).str.replace(",", "", regex=False).str.strip(),
    errors="coerce",
)

df_gross = df.dropna(subset=["IMDB_Rating", "Gross_clean"])

plt.scatter(
    df_gross["IMDB_Rating"],
    df_gross["Gross_clean"],
    alpha=0.4,
    s=15,
    color="steelblue",
)
plt.title("IMDB Rating vs Zarada")
plt.xlabel("IMDB Rating")
plt.ylabel("Gross ($)")
plt.tight_layout()
plt.show()

zanrovi = (
    df["Genre"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
    .unique()
)

zanr_prosjek = pd.Series({
    z: df.loc[
        df["Genre"].fillna("").str.contains(rf"\b{z}\b", regex=True),
        "Gross_clean",
    ].mean()
    for z in zanrovi
}).dropna().sort_values(ascending=False)

najbolji_zanr = zanr_prosjek.index[0]
najlosiji_zanr = zanr_prosjek.index[-1]

print(zanr_prosjek)
print(
    f'Žanr {najbolji_zanr} ima prosječnu zaradu {zanr_prosjek.iloc[0]:.2f}, dok žanr {najlosiji_zanr} ima prosječnu zaradu {zanr_prosjek.iloc[-1]:.2f}. Filmovi žanra {najbolji_zanr} u prosjeku zarađuju više — ali to ne znači da žanr uzrokuje veću zaradu.'
)

redatelji_stats = (
    df.dropna(subset=["Meta_score"])
    .groupby("Director")["Meta_score"]
    .agg(broj_filmova="count", prosjek="mean")
)

top_redatelji = redatelji_stats[redatelji_stats["broj_filmova"] >= 3].sort_values(
    by="prosjek", ascending=False
)

najbolji_redatelj = top_redatelji.index[0]
drugi_redatelj = top_redatelji.index[1]

print(top_redatelji)
print(
    f'Redatelj {najbolji_redatelj} ima prosječni Meta_score {top_redatelji["prosjek"].iloc[0]:.2f}, dok {drugi_redatelj} ima prosječni Meta_score {top_redatelji["prosjek"].iloc[1]:.2f}. {najbolji_redatelj} ima viši prosječni Meta_score — ali to ne znači da redatelj samo po sebi uzrokuje viši Meta_score.'
)