import pandas as pd
import plotly.express as px

# Load the data
df = pd.read_csv('netflix_dataset.csv')

# Create box plot
fig = px.box(df, x='show_type', y='imdb_score', 
            title='IMDB Scores: Movies vs TV Shows',
            color='show_type',
            color_discrete_sequence=['#1FB8CD', '#DB4545'])

# Update layout
fig.update_xaxes(title='Show Type')
fig.update_yaxes(title='IMDB Score')
fig.update_layout(legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5))

# Save charts
fig.write_image('chart.png')
fig.write_image('chart.svg', format='svg')

fig.show()