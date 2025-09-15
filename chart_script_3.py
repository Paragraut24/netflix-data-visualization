import pandas as pd
import plotly.express as px

# Load the Netflix dataset
df = pd.read_csv('netflix_dataset.csv')

# Remove any rows with missing runtime or imdb_score values
df_clean = df.dropna(subset=['runtime', 'imdb_score'])

# Create scatter plot
fig = px.scatter(df_clean, 
                 x='runtime', 
                 y='imdb_score',
                 color='show_type',
                 color_discrete_sequence=['#1FB8CD', '#DB4545'],
                 title='Runtime vs IMDB Score by Content Type')

# Update layout and traces
fig.update_traces(cliponaxis=False)

# Update axis labels (keeping under 15 characters)
fig.update_xaxes(title='Runtime (min)')
fig.update_yaxes(title='IMDB Score')

# Center legend under title since we have 2 items (fewer than 5)
fig.update_layout(legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5))

# Save as both PNG and SVG
fig.write_image('chart.png')
fig.write_image('chart.svg', format='svg')

print("Chart created successfully!")
print(f"Data points plotted: {len(df_clean)}")
print(f"Movies: {len(df_clean[df_clean['show_type'] == 'MOVIE'])}")
print(f"Shows: {len(df_clean[df_clean['show_type'] == 'SHOW'])}")