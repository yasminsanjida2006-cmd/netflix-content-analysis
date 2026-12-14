import pandas as pd

df = pd.read_csv("netflix_titles.csv")

print("Missing values:")
print(df.isnull().sum())

print()
print("Duplicate rows:", df.duplicated().sum())