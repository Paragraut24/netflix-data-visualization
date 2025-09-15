# Netflix Movies and TV Shows Data Visualization Project

A comprehensive data analysis and visualization project using Python, Seaborn, and Matplotlib to explore Netflix content patterns and trends.

## 📊 Project Overview

This project analyzes a Netflix Movies and TV Shows dataset containing 1,000 titles with detailed information about content characteristics, ratings, and production details. The analysis uses various statistical visualization techniques to uncover insights about Netflix's content strategy and audience preferences.

## 🎯 Objectives

1. **Explore Content Distribution**: Analyze the balance between movies and TV shows
2. **Quality Analysis**: Examine rating patterns and quality metrics
3. **Genre Trends**: Identify popular genres and their characteristics  
4. **Temporal Patterns**: Understand content release trends over time
5. **Geographic Distribution**: Analyze content by production countries
6. **Rating Systems Comparison**: Compare different rating metrics (IMDB, TMDB)

## 📁 Dataset Information

- **Source**: Netflix TV Shows and Movies (Kaggle - Victor Soeiro)
- **Size**: 1,000 titles with 13 features
- **Content Split**: 620 Movies (62%) | 380 TV Shows (38%)
- **Year Range**: 1970-2022
- **Features**: Title info, ratings, genres, countries, runtime, age certification

### Key Columns:
- `id`: Unique identifier
- `title`: Content name
- `show_type`: Movie or TV Show
- `release_year`: Year of release
- `runtime`: Duration in minutes
- `imdb_score`: IMDB rating (1-10)
- `imdb_votes`: Number of IMDB votes
- `tmdb_popularity`: TMDB popularity score
- `tmdb_score`: TMDB rating
- `age_certification`: Content rating (G, PG, R, etc.)
- `genres`: List of genres
- `production_countries`: List of production countries
- `seasons`: Number of seasons (TV shows only)

## 🛠 Technologies Used

- **Python 3.x**
- **pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib**: Base plotting library
- **Seaborn**: Statistical data visualization
- **Jupyter Notebook**: Interactive development environment

## 📈 Visualizations Created

### 1. **Bar Charts**
   - Content type distribution (Movies vs TV Shows)
   - Top 10 most popular genres
   - Average IMDB scores by genre

### 2. **Distribution Analysis**
   - IMDB score histogram with KDE curve
   - Age certification pie chart

### 3. **Comparative Analysis**
   - Box plot: IMDB scores (Movies vs TV Shows)
   - Violin plot: IMDB votes by age certification

### 4. **Relationship Exploration**
   - Scatter plot: Runtime vs IMDB score
   - Correlation heatmap: All numerical features

### 5. **Trend Analysis**
   - Line plot: Content releases over time
   - Time series comparison (Movies vs Shows)

## 🔍 Key Insights Discovered

### Content Distribution
- **62% Movies, 38% TV Shows** - Netflix focuses more on movie content
- **Quality Balance**: Similar IMDB score distributions for both content types

### Genre Preferences  
- **Top Genres**: Comedy (167), Romance (153), Sci-Fi (146), Action (145)
- **Highest Quality**: Fantasy content shows best average ratings
- **Wide Variety**: 13+ different genres catering to diverse audiences

### Release Trends
- **Peak Period**: Significant increase in content from 2010 onwards
- **Recent Focus**: Heavy emphasis on 2015-2022 releases
- **Strategic Shift**: Clear trend toward more recent content acquisition

### Quality Metrics
- **Average IMDB Score**: 6.44/10 across all content
- **Rating Distribution**: Most content rated between 5.5-7.5
- **Strong Correlation**: IMDB and TMDB scores highly correlated (r > 0.85)

### Geographic Diversity
- **US Dominance**: 40.1% of content from United States
- **International Mix**: Strong representation from UK (12.3%) and India (10.6%)
- **Global Strategy**: Content from 15+ countries showing international focus

### Age Demographics
- **Adult Content**: R-rated dominates (24.4%), followed by PG-13 (21.3%)
- **Family Balance**: 20.1% suitable for general/family audiences
- **Broad Appeal**: Good distribution across age groups

## 📊 Visualization Examples

### Distribution of Movies vs TV Shows
Shows the content type breakdown with clear visual representation of Netflix's movie-focused strategy.

### IMDB Score Distribution  
Reveals the quality distribution pattern with most content falling in the moderate-to-good rating range.

### Runtime vs IMDB Score Relationship
Explores whether longer content correlates with higher ratings (weak correlation found).

### Content Releases Over Time
Demonstrates Netflix's evolution and strategic shift toward recent content acquisition.

### Genre Popularity Analysis
Identifies audience preferences and content strategy focus areas.

## 🚀 How to Run the Project

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn jupyter
```

### Execution Steps
1. **Clone the repository**
   ```bash
   git clone [your-repo-url]
   cd netflix-data-visualization
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analysis**
   ```bash
   python Netflix_Data_Analysis.py
   ```

4. **Or use Jupyter Notebook**
   ```bash
   jupyter notebook Netflix_Analysis.ipynb
   ```

## 📂 Repository Structure

```
netflix-data-visualization/
│
├── data/
│   ├── netflix_dataset.csv          # Main dataset
│   ├── genre_analysis.csv           # Processed genre data
│   └── country_analysis.csv         # Processed country data
│
├── analysis/
│   ├── Netflix_Data_Analysis.py     # Complete analysis script
│   └── Netflix_Analysis.ipynb       # Jupyter notebook version
│
├── visualizations/
│   ├── content_distribution.png     # All generated charts
│   ├── imdb_score_histogram.png
│   ├── genre_popularity.png
│   └── [other visualization files]
│
├── README.md                        # This file
├── requirements.txt                 # Python dependencies
└── .gitignore                      # Git ignore rules
```

## 🎨 Visualization Techniques Used

- **Statistical Plots**: Box plots, violin plots, histograms
- **Relationship Analysis**: Scatter plots, correlation heatmaps  
- **Categorical Analysis**: Bar charts, pie charts
- **Temporal Analysis**: Line plots, time series
- **Comparative Analysis**: Side-by-side comparisons
- **Distribution Analysis**: KDE curves, probability distributions

## 📋 Future Enhancements

- **Interactive Visualizations**: Plotly/Dash integration
- **Machine Learning**: Content recommendation system
- **Sentiment Analysis**: Review text analysis
- **Real-time Updates**: Live data integration
- **Geographic Mapping**: World map visualizations
- **Advanced Analytics**: Clustering and classification

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Dataset Source**: Victor Soeiro (Kaggle)
- **Data Collection**: JustWatch platform
- **Libraries**: Python data science community
- **Inspiration**: Netflix content analysis research

## 📞 Contact Information

**Your Name**  
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- Email: your.email@example.com

---

### 📊 Project Statistics
- **Lines of Code**: 500+
- **Visualizations**: 10 comprehensive charts
- **Data Points**: 1,000 Netflix titles
- **Analysis Time**: Comprehensive exploration
- **Insights Generated**: 15+ key findings

**Made with ❤️ for data visualization and Netflix content analysis**