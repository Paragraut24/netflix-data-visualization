# Create processed data for visualizations
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set up the plotting environment
plt.style.use('default')
sns.set_palette("Set2")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11

# Create a comprehensive analysis
print("Creating visualization data...")

# 1. Data for genre analysis
genre_data = []
for idx, row in df.iterrows():
    for genre in row['genres']:
        genre_data.append({
            'title': row['title'],
            'genre': genre,
            'show_type': row['show_type'],
            'imdb_score': row['imdb_score'],
            'release_year': row['release_year'],
            'runtime': row['runtime']
        })

genre_df = pd.DataFrame(genre_data)

# 2. Data for country analysis  
country_data = []
for idx, row in df.iterrows():
    for country in row['production_countries']:
        country_data.append({
            'title': row['title'],
            'country': country,
            'show_type': row['show_type'],
            'imdb_score': row['imdb_score'],
            'release_year': row['release_year']
        })

country_df = pd.DataFrame(country_data)

print("Data preparation complete. Creating visualizations...")

# Let me save the data as CSV first for the repository
df.to_csv('netflix_dataset.csv', index=False)
print("Saved dataset as netflix_dataset.csv")

print("Basic dataset statistics:")
print(f"Total titles: {len(df)}")
print(f"Movies: {len(df[df['show_type'] == 'MOVIE'])}")
print(f"TV Shows: {len(df[df['show_type'] == 'SHOW'])}")
print(f"Average IMDB Score: {df['imdb_score'].mean():.2f}")
print(f"Year range: {df['release_year'].min()} - {df['release_year'].max()}")