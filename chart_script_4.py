import pandas as pd
import plotly.express as px

# Load the Netflix dataset
df = pd.read_csv("netflix_dataset.csv")

# Check the structure of the data
print("Columns:", df.columns.tolist())
print("\nFirst few rows:")
print(df.head())
print("\nData shape:", df.shape)

# Check for the type column (Movies vs TV Shows)
if 'type' in df.columns:
    type_col = 'type'
elif 'show_type' in df.columns:
    type_col = 'show_type'
else:
    # Find column with Movie/TV Show data
    for col in df.columns:
        if df[col].dtype == 'object':
            unique_vals = df[col].unique()
            if any('movie' in str(val).lower() for val in unique_vals) and any('tv' in str(val).lower() for val in unique_vals):
                type_col = col
                break

print(f"\nUsing type column: {type_col}")
print(f"Unique values: {df[type_col].unique()}")

# Group by release_year and type to count titles
yearly_counts = df.groupby(['release_year', type_col]).size().reset_index(name='count')

print("\nGrouped data sample:")
print(yearly_counts.head(10))

# Create the line plot with custom colors
fig = px.line(yearly_counts, 
              x='release_year', 
              y='count', 
              color=type_col,
              title='Netflix Content by Year',
              labels={'release_year': 'Release Year', 'count': 'Title Count', type_col: 'Content Type'},
              color_discrete_sequence=['#1FB8CD', '#DB4545'])

# Update traces for cliponaxis
fig.update_traces(cliponaxis=False)

# Center legend under title (2 legend items <= 5)
fig.update_layout(legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5))

# Save as both PNG and SVG
fig.write_image("netflix_releases.png")
fig.write_image("netflix_releases.svg", format="svg")

fig.show()