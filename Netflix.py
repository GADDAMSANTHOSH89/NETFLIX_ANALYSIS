"""
Netflix Data Analysis Script

This script loads, cleans, and analyzes Netflix's movie and TV show dataset. It uses a modern dark theme for all visualizations, making insights easy to present and understand in interviews or meetings.
"""
import warnings
warnings.filterwarnings("ignore")  # Hide warnings for clean output
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from collections import Counter

#Load dataset
df = pd.read_csv("netflix_titles.csv")
# Modern look for plots
sns.set_theme(style="darkgrid", palette="dark", font_scale=1.2)
plt.rcParams.update({
    "axes.titlesize": 16,
    "axes.labelsize": 13,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "figure.autolayout": True,
    "figure.facecolor": "#22223b",
    "axes.facecolor": "#22223b",
    "savefig.facecolor": "#22223b",
    "axes.edgecolor": "#4a4e69",
    "axes.labelcolor": "#f2e9e4",
    "xtick.color": "#f2e9e4",
    "ytick.color": "#f2e9e4",
    "text.color": "#f2e9e4",
    "axes.titlecolor": "#f2e9e4"
})

#Data Preprocessing
print("\n--- Dataset Info ---")
print(df.info())
print("\n--- Missing Values ---")
print(df.isnull().sum())

#Converting 'date_added' to datetime
df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), errors='coerce')

#Create new columns
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

#Fill missing values
df['director'] = df['director'].fillna("Not Available")
df['country'] = df['country'].fillna("Not Available")
df['cast'] = df['cast'].fillna("Not Available")
df['rating'] = df['rating'].fillna("Not Rated")

#Exploratory Data Analysis
#1. Movie vs TV Show Count
plt.figure(figsize=(7,5))
ax = sns.countplot(data=df, x='type', palette='Set2')
ax.set_title("Movies vs TV Shows", fontsize=16, weight='bold')
ax.set_xlabel("")
ax.set_ylabel("Count")
for container in ax.containers:
    ax.bar_label(container, label_type='edge', fontsize=12)
plt.tight_layout()
plt.savefig("1_type_distribution_modern.png")
plt.show()

#2. Content added per year
plt.figure(figsize=(10,6))
ax = df['year_added'].value_counts().sort_index().plot(kind='bar', color='#00b4d8')
plt.title("Content Added per Year", fontsize=16, weight='bold')
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("2_year_added_modern.png")
plt.show()

#3. Top 10 Countries
top_countries = df['country'].value_counts().head(10)
plt.figure(figsize=(9,6))
ax = top_countries.plot(kind='barh', color='#ffb4a2')
ax.set_title("Top 10 Countries with Most Content", fontsize=16, weight='bold')
ax.set_xlabel("Number of Titles")
ax.set_ylabel("")
for i, v in enumerate(top_countries):
    ax.text(v + 5, i, str(v), color='black', va='center', fontsize=12)
plt.tight_layout()
plt.savefig("3_top_countries_modern.png")
plt.show()

#4. Ratings Distribution
plt.figure(figsize=(9,7))
ax = sns.countplot(data=df, y='rating', order=df['rating'].value_counts().index[:10], palette='coolwarm')
ax.set_title("Top 10 Ratings on Netflix", fontsize=16, weight='bold')
ax.set_xlabel("Count")
ax.set_ylabel("Rating")
for container in ax.containers:
    ax.bar_label(container, label_type='edge', fontsize=12)
plt.tight_layout()
plt.savefig("4_rating_distribution_modern.png")
plt.show()

#5. Top Genres
genres = df['listed_in'].dropna().str.split(', ')
all_genres = [genre for sublist in genres for genre in sublist]
top_genres = pd.Series(Counter(all_genres)).nlargest(10)
plt.figure(figsize=(11,6))
ax = top_genres.plot(kind='bar', color='#7209b7')
ax.set_title("Top 10 Genres", fontsize=16, weight='bold')
ax.set_ylabel("Frequency")
ax.set_xlabel("")
for i, v in enumerate(top_genres):
    ax.text(i, v + 5, str(v), color='black', ha='center', fontsize=12)
plt.tight_layout()
plt.savefig("5_top_genres_modern.png")
plt.show()

#Deep Dive: Duration & Directors
#Clean duration (for movies only)
movie_df = df[df['type'] == 'Movie'].copy()
movie_df['duration'] = movie_df['duration'].str.replace(" min", "")
#Filter only non-null duration values first
movie_df = movie_df[movie_df['duration'].notna()]

#Now safely apply isdigit
movie_df = movie_df[movie_df['duration'].str.extract('(\d+)')[0].notna()]

movie_df['duration'] = movie_df['duration'].astype(int)

#Movie Duration Distribution
plt.figure(figsize=(11,6))
ax = sns.histplot(movie_df['duration'], bins=30, kde=True, color='#43aa8b')
ax.set_title("Movie Duration Distribution", fontsize=16, weight='bold')
ax.set_xlabel("Duration (minutes)")
ax.set_ylabel("Count")
plt.tight_layout()
plt.savefig("6_movie_duration_modern.png")
plt.show()

#Top Directors
plt.figure(figsize=(11,6))
ax = df['director'].value_counts().head(10).plot(kind='bar', color='#f3722c')
ax.set_title("Top 10 Directors on Netflix", fontsize=16, weight='bold')
ax.set_ylabel("Number of Titles")
ax.set_xlabel("")
plt.xticks(rotation=45)
for i, v in enumerate(df['director'].value_counts().head(10)):
    ax.text(i, v + 2, str(v), color='black', ha='center', fontsize=12)
plt.tight_layout()
plt.savefig("7_top_directors_modern.png")
plt.show()

#Optional: Plotly Interactive Chart
fig = px.bar(
    x=df['rating'].value_counts().head(10).index,
    y=df['rating'].value_counts().head(10).values,
    title='Top 10 Ratings (Interactive)',
    labels={'x':'Rating', 'y':'Count'},
    color=df['rating'].value_counts().head(10).values,
    color_continuous_scale='Viridis',
    template='plotly_dark'
)
fig.update_layout(title_font_size=18, xaxis_title='Rating', yaxis_title='Count')
fig.write_html("8_plotly_ratings_modern_dark.html")  # Saves interactive chart as HTML
fig.show()

#Summary
print("\n--- Summary of Insights ---")
print("1. Netflix has more Movies than TV Shows.")
print("2. Most content was added between 2018 to 2021.")
print("3. Top countries with content are: US, India, UK.")
print("4. Common ratings: TV-MA, TV-14, R.")
print("5. Drama, International TV Shows, and Comedies dominate genres.")
