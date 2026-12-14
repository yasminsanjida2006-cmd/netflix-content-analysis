import pandas as pd

df = pd.read_csv("netflix_titles.csv")

# Fill missing text columns with "Unknown"
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")

# Remove rows where these have very few missing values
df = df.dropna(subset=["date_added", "rating", "duration"])

# Make date_added a real date and get the year
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), format="%B %d, %Y")
df["year_added"] = df["date_added"].dt.year

# Save the clean file
df.to_csv("netflix_clean.csv", index=False)

print("Clean shape:", df.shape)
print("Missing values left:", df.isnull().sum().sum())