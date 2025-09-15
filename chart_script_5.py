import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the data
df = pd.read_csv("netflix_dataset.csv")

# Remove any rows with missing values in the columns we need
df_clean = df.dropna(subset=['age_certification', 'imdb_votes'])

# Remove rows with zero or negative votes for log scale
df_clean = df_clean[df_clean['imdb_votes'] > 0]

# Define brand colors with better contrast
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C', '#B4413C', '#964325', '#944454']

# Create violin plot
fig = px.violin(df_clean, x='age_certification', y='imdb_votes', 
                title="IMDB Votes by Age Rating",
                color='age_certification',
                color_discrete_sequence=colors)

# Apply log scale to y-axis with better formatting
fig.update_yaxes(
    type="log", 
    title="IMDB Votes",
    tickvals=[10, 100, 1000, 10000, 100000, 1000000],
    ticktext=['10', '100', '1k', '10k', '100k', '1m']
)

# Update x-axis with larger font size
fig.update_xaxes(
    title="Age Rating",
    tickfont=dict(size=14)
)

# Increase violin width and hide legend
fig.update_traces(width=0.8)
fig.update_layout(showlegend=False)

# Save as both PNG and SVG
fig.write_image("chart.png")
fig.write_image("chart.svg", format="svg")

print("Chart saved as chart.png and chart.svg")
print(f"Data shape: {df_clean.shape}")
print(f"Age certifications: {sorted(df_clean['age_certification'].unique())}")
print(f"IMDB votes range: {df_clean['imdb_votes'].min()} to {df_clean['imdb_votes'].max()}")