import pandas as pd

df = pd.read_csv("netflix_clean.csv")

print("1. Top 10 countries")
countries = df["country"].str.split(", ").explode()
countries = countries[countries != "Unknown"]
print(countries.value_counts().head(10))

print()
print("2. Top 10 genres")
genres = df["listed_in"].str.split(", ").explode()
print(genres.value_counts().head(10))