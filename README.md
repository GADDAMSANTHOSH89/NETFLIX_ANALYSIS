[README.md](https://github.com/user-attachments/files/22122930/README.md)
# Netflix Data Analysis

This project analyzes the Netflix movies and TV shows dataset using Python. It provides insights into content trends, ratings, genres, and more, with modern dark-themed visualizations for easy presentation.

## Features
- Loads and cleans the Netflix dataset (`netflix_titles.csv`)
- Handles missing values and date formatting
- Creates new columns for year and month added
- Visualizes:
  - Movies vs TV Shows
  - Content added per year
  - Top 10 countries
  - Ratings distribution
  - Top genres
  - Movie duration distribution
  - Top directors
- Interactive Plotly chart for ratings
- All plots use a modern dark theme

## How to Run
1. Make sure you have Python 3 installed.
2. Install required packages:
   ```
   pip install pandas numpy matplotlib seaborn plotly
   ```
3. Place `netflix_titles.csv` in the project folder.
4. Run the script:
   ```
   python netflix.py
   ```
5. View the generated PNG and HTML files for visualizations.

## Example Output
- `1_type_distribution_modern.png`: Movies vs TV Shows
- `2_year_added_modern.png`: Content added per year
- `3_top_countries_modern.png`: Top countries
- `4_rating_distribution_modern.png`: Ratings distribution
- `5_top_genres_modern.png`: Top genres
- `6_movie_duration_modern.png`: Movie duration
- `7_top_directors_modern.png`: Top directors
- `8_plotly_ratings_modern_dark.html`: Interactive ratings chart
- OUTPUT_IMAGES LINK :- https://drive.google.com/drive/folders/1avkPtgNCd5r7FwoWvdjgJqNBF6sO7_w6?usp=sharing

## Summary of Insights
- Netflix has more Movies than TV Shows.
- Most content was added between 2018 to 2021.
- Top countries with content are: US, India, UK.
- Common ratings: TV-MA, TV-14, R.
- Drama, International TV Shows, and Comedies dominate genres.

## License
This project is for educational and interview purposes.
