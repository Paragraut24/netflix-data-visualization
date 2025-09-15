import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the data
df = pd.read_csv("genre_analysis.csv")

# Display first few rows to understand the data structure
print("Data preview:")
print(df.head())
print("\nColumn names:")
print(df.columns.tolist())

# Create bar chart
fig = px.bar(df, 
             x='genre', 
             y='avg_imdb_score',
             title='Avg IMDB Scores by Genre',
             color_discrete_sequence=['#1FB8CD'])

# Update traces for styling
fig.update_traces(cliponaxis=False)

# Rotate x-axis labels for better readability
fig.update_xaxes(tickangle=-45, title='Genre')
fig.update_yaxes(title='Avg IMDB Score')

# Save the chart as both PNG and SVG
fig.write_image("chart.png")
fig.write_image("chart.svg", format="svg")

fig.show()