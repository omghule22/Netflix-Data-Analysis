import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("netflix_titles.xlsx")

# Keep the standard Netflix dataset columns and remove accidental extra Excel columns
columns = [
    "show_id", "type", "title", "director", "cast", "country",
    "date_added", "release_year", "rating", "duration",
    "listed_in", "description"
]
df = df[columns].copy()

# Replace blank strings with missing values
for col in ["director", "cast", "country", "rating", "duration", "date_added"]:
    df[col] = df[col].replace(r"^\s*$", pd.NA, regex=True)

# Basic dataset information
print("Dataset shape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nContent type:\n", df["type"].value_counts())
print("\nTop ratings:\n", df["rating"].value_counts().head(10))

# 1. Movies vs TV Shows
df["type"].value_counts().plot(kind="bar", figsize=(7, 5))
plt.title("Netflix Content by Type")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 2. Top ratings
df["rating"].value_counts().head(10).sort_values().plot(
    kind="barh", figsize=(8, 5)
)
plt.title("Top Netflix Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.tight_layout()
plt.show()

# 3. Titles by release year
df["release_year"].value_counts().sort_index().plot(figsize=(9, 5))
plt.title("Netflix Titles by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(alpha=0.25)
plt.tight_layout()
plt.show()

# 4. Top countries
countries = (
    df["country"].dropna()
    .str.split(", ")
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
)
countries.sort_values().plot(kind="barh", figsize=(8, 5))
plt.title("Top 10 Countries Represented")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

# 5. Top genres
genres = (
    df["listed_in"].dropna()
    .str.split(", ")
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
)
genres.sort_values().plot(kind="barh", figsize=(8, 5))
plt.title("Top 10 Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()
