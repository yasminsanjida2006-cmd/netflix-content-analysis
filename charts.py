import pandas as pd
import matplotlib.pyplot as plt

# Dark aesthetic style
plt.rcParams.update({
    "figure.facecolor": "#1e1e2f",
    "axes.facecolor": "#1e1e2f",
    "savefig.facecolor": "#1e1e2f",
    "text.color": "white",
    "axes.labelcolor": "#cccccc",
    "xtick.color": "#cccccc",
    "ytick.color": "#cccccc",
    "axes.edgecolor": "#444466",
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
})

df = pd.read_csv("netflix_clean.csv")

# Chart 1: Movies vs TV Shows (pink + cyan)
df["type"].value_counts().plot(kind="bar", color=["#FF6B9D", "#00D4FF"])
plt.title("Movies vs TV Shows")
plt.xlabel("")
plt.ylabel("Number of titles")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("chart1_type.png")
plt.close()

# Chart 2: Titles added per year (yellow line)
df["year_added"].value_counts().sort_index().plot(kind="line", marker="o", color="#FFC107", linewidth=2.5)
plt.title("Titles Added Per Year")
plt.xlabel("Year")
plt.ylabel("Number of titles")
plt.tight_layout()
plt.savefig("chart2_year.png")
plt.close()

# Chart 3: Top 10 countries (green)
countries = df["country"].str.split(", ").explode()
countries = countries[countries != "Unknown"]
countries.value_counts().head(10).sort_values().plot(kind="barh", color="#2ECC71")
plt.title("Top 10 Countries")
plt.xlabel("Number of titles")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart3_countries.png")
plt.close()

# Chart 4: Top 10 genres (purple)
genres = df["listed_in"].str.split(", ").explode()
genres.value_counts().head(10).sort_values().plot(kind="barh", color="#B57BFF")
plt.title("Top 10 Genres")
plt.xlabel("Number of titles")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart4_genres.png")
plt.close()

print("All 4 charts saved!")