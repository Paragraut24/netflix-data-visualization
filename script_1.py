# Data preprocessing and exploration
print("=== DATA EXPLORATION ===")
print(f"Dataset Shape: {df.shape}")
print(f"Number of Movies: {len(df[df['show_type'] == 'MOVIE'])}")
print(f"Number of TV Shows: {len(df[df['show_type'] == 'SHOW'])}")

print("\n=== BASIC STATISTICS ===")
print(df.describe())

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== SHOW TYPE DISTRIBUTION ===")
print(df['show_type'].value_counts())

print("\n=== AGE CERTIFICATION DISTRIBUTION ===")
print(df['age_certification'].value_counts())

print("\n=== RELEASE YEAR RANGE ===")
print(f"Earliest: {df['release_year'].min()}")
print(f"Latest: {df['release_year'].max()}")

# Process genres for analysis
print("\n=== PROCESSING GENRES ===")
all_genres = []
for genre_list in df['genres']:
    all_genres.extend(genre_list)

genre_counts = pd.Series(all_genres).value_counts()
print("Top 10 genres:")
print(genre_counts.head(10))

# Process countries
print("\n=== PROCESSING COUNTRIES ===")
all_countries = []
for country_list in df['production_countries']:
    all_countries.extend(country_list)

country_counts = pd.Series(all_countries).value_counts()
print("Top 10 production countries:")
print(country_counts.head(10))