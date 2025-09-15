import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# Load the Netflix dataset
df = pd.read_csv('netflix_dataset.csv')

# Check the data and imdb_score column
print("Dataset shape:", df.shape)
print("IMDB score column info:")
print(df['imdb_score'].describe())
print("Non-null IMDB scores:", df['imdb_score'].notna().sum())

# Filter out null values for the histogram
imdb_scores = df['imdb_score'].dropna()

# Create histogram
fig = go.Figure(data=[go.Histogram(
    x=imdb_scores,
    nbinsx=25,  # Good number of bins for distribution
    marker_color='#1FB8CD',  # Using the primary brand color
    opacity=0.8,
    name='IMDB Scores'
)])

# Update layout with proper labels and title
fig.update_layout(
    title='Netflix IMDB Score Distribution',
    xaxis_title='IMDB Score',
    yaxis_title='Frequency',
    showlegend=False
)

# Update traces to follow instructions
fig.update_traces(cliponaxis=False)

# Save as both PNG and SVG
fig.write_image('netflix_histogram.png')
fig.write_image('netflix_histogram.svg', format='svg')

fig.show()