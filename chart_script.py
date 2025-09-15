import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the Netflix dataset
df = pd.read_csv('netflix_dataset.csv')

# Get the distribution of content types
content_counts = df['show_type'].value_counts()

# Create the bar chart
fig = go.Figure(data=[
    go.Bar(
        x=content_counts.index,
        y=content_counts.values,
        marker_color=['#1FB8CD', '#DB4545']  # Using brand colors
    )
])

# Update layout
fig.update_layout(
    title='Netflix Content Distribution',
    xaxis_title='Content Type',
    yaxis_title='Count',
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5)
)

# Update traces
fig.update_traces(cliponaxis=False)

# Format y-axis to show abbreviated numbers
fig.update_yaxes(tickformat='.0f')

# Save the chart as both PNG and SVG
fig.write_image('chart.png')
fig.write_image('chart.svg', format='svg')

print("Chart saved successfully!")
print(f"Content distribution: {content_counts.to_dict()}")