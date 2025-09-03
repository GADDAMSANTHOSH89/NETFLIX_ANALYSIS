Netflix Data Analysis – README Highlights
📌 Features

Loads & cleans Netflix dataset (netflix_titles.csv)

Handles missing values and date formatting

Creates new columns: year_added, month_added

Visualizations include:

Movies vs TV Shows

Content added per year

Top 10 countries

Ratings distribution

Top genres

Movie duration distribution

Top directors

Interactive Plotly chart for ratings

All plots use a modern dark theme

📌 How to Run

Install Python 3

Install required packages:

pip install pandas numpy matplotlib seaborn plotly


Place netflix_titles.csv in the project folder

Run script:

python netflix.py


Check PNG & HTML outputs

📌 Example Output Files

1_type_distribution_modern.png → Movies vs TV Shows

2_year_added_modern.png → Content per year

3_top_countries_modern.png → Top countries

4_rating_distribution_modern.png → Ratings distribution

5_top_genres_modern.png → Top genres

6_movie_duration_modern.png → Movie duration

7_top_directors_modern.png → Top directors

8_plotly_ratings_modern_dark.html → Interactive ratings chart

📌 Insights

Netflix has more Movies than TV Shows

Most content was added 2018–2021

Top countries: US, India, UK

Common ratings: TV-MA, TV-14, R

Popular genres: Drama, International TV Shows, Comedies
