# Process genres and countries for additional analysis
import pandas as pd
import numpy as np
import ast

# Read back the dataset
df = pd.read_csv('netflix_dataset.csv')

# Process genres - expand the genre lists
print("Processing genres...")
all_genres = []
for idx, row in df.iterrows():
    # Convert string representation of list back to list
    genres = ast.literal_eval(row['genres'])
    for genre in genres:
        all_genres.append({
            'title': row['title'],
            'genre': genre,
            'show_type': row['show_type'],
            'imdb_score': row['imdb_score'],
            'release_year': row['release_year'],
            'runtime': row['runtime']
        })

genre_df = pd.DataFrame(all_genres)
genre_counts = genre_df['genre'].value_counts().head(10)

# Create genre analysis data
genre_analysis = []
for genre in genre_counts.index:
    genre_data = genre_df[genre_df['genre'] == genre]
    genre_analysis.append({
        'genre': genre,
        'count': len(genre_data),
        'avg_imdb_score': genre_data['imdb_score'].mean(),
        'avg_runtime': genre_data['runtime'].mean()
    })

genre_analysis_df = pd.DataFrame(genre_analysis)
genre_analysis_df.to_csv('genre_analysis.csv', index=False)

# Process countries
print("Processing countries...")
all_countries = []
for idx, row in df.iterrows():
    countries = ast.literal_eval(row['production_countries'])
    for country in countries:
        all_countries.append({
            'title': row['title'],
            'country': country,
            'show_type': row['show_type'],
            'imdb_score': row['imdb_score'],
            'release_year': row['release_year']
        })

country_df = pd.DataFrame(all_countries)
country_counts = country_df['country'].value_counts().head(10)

# Create country analysis data
country_analysis = []
for country in country_counts.index:
    country_data = country_df[country_df['country'] == country]
    country_analysis.append({
        'country': country,
        'count': len(country_data),
        'avg_imdb_score': country_data['imdb_score'].mean()
    })

country_analysis_df = pd.DataFrame(country_analysis)
country_analysis_df.to_csv('country_analysis.csv', index=False)

print("Top 10 Genres by Count:")
print(genre_analysis_df)
print("\nTop 10 Countries by Count:")
print(country_analysis_df)