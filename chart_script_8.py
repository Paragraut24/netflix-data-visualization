import pandas as pd
import plotly.graph_objects as go
import numpy as np

# Load the dataset
df = pd.read_csv('netflix_dataset.csv')

# Select the specified numerical variables
columns = ['release_year', 'runtime', 'imdb_score', 'imdb_votes', 'tmdb_popularity', 'tmdb_score']

# Filter to only include these columns and remove any rows with missing values
correlation_data = df[columns].dropna()

# Calculate correlation matrix
corr_matrix = correlation_data.corr()

# Create abbreviated labels (max 15 characters)
labels = ['Release Yr', 'Runtime', 'IMDB Score', 'IMDB Votes', 'TMDB Pop', 'TMDB Score']

# Create heatmap
fig = go.Figure(data=go.Heatmap(
    z=corr_matrix.values,
    x=labels,
    y=labels,
    colorscale='RdBu',
    zmid=0,
    text=np.round(corr_matrix.values, 2),
    texttemplate='%{text}',
    textfont={"size": 12},
    hoverongaps=False,
    hovertemplate='%{y} vs %{x}<br>Correlation: %{z:.2f}<extra></extra>'
))

fig.update_layout(
    title='Netflix Variables Correlation',
    xaxis=dict(side='bottom'),
    yaxis=dict(side='left')
)

# Save as both PNG and SVG
fig.write_image("correlation_heatmap.png")
fig.write_image("correlation_heatmap.svg", format="svg")

fig.show()