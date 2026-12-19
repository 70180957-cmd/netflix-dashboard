import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Consistent theme
PRIMARY_COLOR = "#E50914"   # Netflix Red
SECONDARY_COLOR = "#221F1F" # Dark Gray
PALETTE = ["#E50914", "#B81D24", "#564D4D", "#8C8C8C", "#221F1F", "#F5F5F1"]

sns.set_theme(style="whitegrid")


def _style_ax(ax, title, xlabel="", ylabel=""):
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12, color="#221F1F")
    ax.set_xlabel(xlabel, fontsize=10, color="#333333")
    ax.set_ylabel(ylabel, fontsize=10, color="#333333")
    ax.tick_params(labelsize=9)


# 1. Pie Chart
def plot_pie_type(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    counts = df['type'].value_counts()
    colors = [PRIMARY_COLOR, SECONDARY_COLOR][:len(counts)]
    ax.pie(
        counts.values,
        labels=counts.index,
        autopct='%1.1f%%',
        startangle=140,
        colors=colors,
        textprops={'fontsize': 11, 'fontweight': 'bold'}
    )
    ax.set_title("1. Movies vs TV Shows Distribution", fontsize=13, fontweight="bold", pad=12)
    plt.tight_layout()
    return fig


# 2. Histogram
def plot_histogram_year(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.histplot(df['release_year'], bins=25, kde=True, color=PRIMARY_COLOR, ax=ax)
    _style_ax(ax, "2. Release Year Distribution", "Release Year", "Number of Titles")
    plt.tight_layout()
    return fig


# 3. Line Chart
def plot_line_trend(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    yearly = df.dropna(subset=['year_added']).groupby('year_added').size()
    if not yearly.empty:
        ax.plot(yearly.index, yearly.values, marker='o', color=PRIMARY_COLOR, linewidth=2.5, label="Titles Added")
        ax.legend()
    _style_ax(ax, "3. Content Added Over Time", "Year Added", "Count")
    plt.tight_layout()
    return fig


# 4. Bar Chart
def plot_bar_countries(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    top_countries = df[df['primary_country'] != 'Unknown']['primary_country'].value_counts().head(10)
    if not top_countries.empty:
        sns.barplot(x=top_countries.values, y=top_countries.index, color=PRIMARY_COLOR, ax=ax)
    _style_ax(ax, "4. Top 10 Content-Producing Countries", "Number of Titles", "Country")
    plt.tight_layout()
    return fig


# 5. Scatter Plot
def plot_scatter_year_duration(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sample_df = df.sample(n=min(1000, len(df)), random_state=42) if len(df) > 0 else df
    sns.scatterplot(
        data=sample_df,
        x='release_year',
        y='duration_num',
        hue='type',
        palette={"Movie": PRIMARY_COLOR, "TV Show": SECONDARY_COLOR},
        alpha=0.6,
        ax=ax
    )
    _style_ax(ax, "5. Release Year vs Duration", "Release Year", "Duration (Min / Seasons)")
    plt.tight_layout()
    return fig


# 6. Box Plot
def plot_box_release_year(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.boxplot(
        data=df,
        x='type',
        y='release_year',
        palette={"Movie": PRIMARY_COLOR, "TV Show": SECONDARY_COLOR},
        ax=ax
    )
    _style_ax(ax, "6. Release Year Spread & Outliers", "Content Type", "Release Year")
    plt.tight_layout()
    return fig


# 7. Heatmap (Correlation Matrix)
def plot_heatmap_corr(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    numeric_cols = ['release_year', 'duration_num', 'year_added', 'month_added']
    corr_df = df[numeric_cols].dropna().corr()
    if not corr_df.empty:
        sns.heatmap(corr_df, annot=True, fmt=".2f", cmap="Reds", linewidths=0.5, ax=ax)
    _style_ax(ax, "7. Feature Correlation Heatmap")
    plt.tight_layout()
    return fig


# 8. Area Chart
def plot_area_cumulative(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    yearly = df.dropna(subset=['year_added']).groupby('year_added').size().cumsum()
    if not yearly.empty:
        ax.fill_between(yearly.index, yearly.values, color=PRIMARY_COLOR, alpha=0.4)
        ax.plot(yearly.index, yearly.values, color=PRIMARY_COLOR, linewidth=2, label="Cumulative Titles")
        ax.legend(loc="upper left")
    _style_ax(ax, "8. Cumulative Content Growth", "Year Added", "Total Titles")
    plt.tight_layout()
    return fig


# 9. Count Plot
def plot_count_ratings(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    top_ratings = df['rating'].value_counts().head(10).index
    sns.countplot(
        data=df[df['rating'].isin(top_ratings)],
        y='rating',
        order=top_ratings,
        color=SECONDARY_COLOR,
        ax=ax
    )
    _style_ax(ax, "9. Count of Titles by Rating (Top 10)", "Count", "Rating")
    plt.tight_layout()
    return fig


# 10. Violin Plot
def plot_violin_duration(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    movies_df = df[df['type'] == 'Movie']
    top_genres = movies_df['primary_genre'].value_counts().head(5).index
    plot_data = movies_df[movies_df['primary_genre'].isin(top_genres)]
    if not plot_data.empty:
        sns.violinplot(data=plot_data, x='primary_genre', y='duration_num', color=PRIMARY_COLOR, ax=ax)
        ax.tick_params(axis='x', rotation=20)
    _style_ax(ax, "10. Movie Duration Density (Top 5 Genres)", "Genre", "Duration (Minutes)")
    plt.tight_layout()
    return fig