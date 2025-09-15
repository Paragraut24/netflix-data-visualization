import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the data
df = pd.read_csv("genre_analysis.csv")

# Get top 10 genres by count
top_10_genres = df.nlargest(10, 'count')

# Define colors from the brand palette
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C', 
          '#B4413C', '#964325', '#944454', '#13343B', '#DB4545']

# Create horizontal bar chart
fig = go.Figure()

fig.add_trace(go.Bar(
    x=top_10_genres['count'],
    y=top_10_genres['genre'],
    orientation='h',
    marker=dict(color=colors[:len(top_10_genres)]),
    showlegend=False
))

# Update layout
fig.update_layout(
    title="Top 10 Netflix Genres",
    xaxis_title="Count",
    yaxis_title="Genre"
)

# Update traces
fig.update_traces(cliponaxis=False)

# Format x-axis to show abbreviated numbers
fig.update_xaxes(tickformat=".0s")

# Reverse y-axis to show highest count at top
fig.update_yaxes(categoryorder="total ascending")

# Save as both PNG and SVG
fig.write_image("chart.png")
fig.write_image("chart.svg", format="svg")

# Show the chart
fig.show()