import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the Netflix dataset
df = pd.read_csv('netflix_dataset.csv')

# Check the age_certification column
print("Age certification value counts:")
age_counts = df['age_certification'].value_counts()
print(age_counts)

# If there are more than 10 categories, group the smaller ones under "Other"
if len(age_counts) > 10:
    # Keep top 9 categories and group the rest as "Other"
    top_categories = age_counts.head(9)
    other_count = age_counts.tail(len(age_counts) - 9).sum()
    
    # Create new series with "Other" category
    chart_data = pd.concat([top_categories, pd.Series([other_count], index=['Other'])])
else:
    chart_data = age_counts

# Define brand colors
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C', 
          '#B4413C', '#964325', '#944454', '#13343B', '#DB4545']

# Create pie chart
fig = go.Figure(data=[go.Pie(
    labels=chart_data.index,
    values=chart_data.values,
    textinfo='label+percent',
    textposition='inside',
    marker=dict(colors=colors[:len(chart_data)])
)])

# Update layout for pie chart specific requirements
fig.update_layout(
    title="Netflix Age Certifications",
    uniformtext_minsize=14, 
    uniformtext_mode='hide'
)

# Save as both PNG and SVG
fig.write_image("chart.png")
fig.write_image("chart.svg", format="svg")

print("Chart saved successfully!")