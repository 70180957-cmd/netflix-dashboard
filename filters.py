import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data
def load_and_clean_data(file_path="data/netflix_titles.csv"):
    """Load and clean the Netflix dataset."""
    df = pd.read_csv(file_path)

    # Remove duplicates if any
    df = df.drop_duplicates()

    # Handle missing values
    df['director'] = df['director'].fillna('Unknown')
    df['cast'] = df['cast'].fillna('Unknown')
    df['country'] = df['country'].fillna('Unknown')
    df['rating'] = df['rating'].fillna('Not Rated')
    df['date_added'] = df['date_added'].str.strip()
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

    # Extract useful columns for time-series and numerical analysis
    df['year_added'] = df['date_added'].dt.year
    df['month_added'] = df['date_added'].dt.month
    df['primary_country'] = df['country'].apply(lambda x: x.split(',')[0].strip())
    df['primary_genre'] = df['listed_in'].apply(lambda x: x.split(',')[0].strip())

    # Extract numeric duration (minutes for Movies, seasons count for TV Shows)
    df['duration_num'] = df['duration'].str.extract(r'(\d+)').astype(float)
    df['duration_num'] = df['duration_num'].fillna(df['duration_num'].median())

    return df


def apply_filters(df):
    """Create sidebar filters and return the filtered dataframe."""
    st.sidebar.header("🎛️ Dashboard Filters")

    # Reset button
    if st.sidebar.button("🔄 Reset / Clear Filters", use_container_width=True):
        st.session_state.clear()
        st.rerun()

    # 1. Search / Text Filter
    search_query = st.sidebar.text_input(
        "🔍 Search Title, Director, or Cast",
        value="",
        key="search_query"
    )

    # 2. Category Filter (Type)
    types = ["All"] + sorted(df['type'].dropna().unique().tolist())
    selected_type = st.sidebar.selectbox(
        "🎬 Content Type",
        options=types,
        index=0,
        key="selected_type"
    )

    # 3. Date / Time Range Filter (Date Added)
    valid_dates = df['date_added'].dropna()
    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()
    date_range = st.sidebar.date_input(
        "📅 Date Added Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        key="date_range"
    )

    # 4. Numerical Range Slider (Release Year)
    min_year = int(df['release_year'].min())
    max_year = int(df['release_year'].max())
    year_range = st.sidebar.slider(
        "📆 Release Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        key="year_range"
    )

    # 5. Multi-Select Filter (Ratings)
    all_ratings = sorted(df['rating'].dropna().unique().tolist())
    selected_ratings = st.sidebar.multiselect(
        "🔞 Ratings",
        options=all_ratings,
        default=[],
        key="selected_ratings"
    )

    # 6. Multi-Select Filter (Genres)
    all_genres = sorted(df['primary_genre'].dropna().unique().tolist())
    selected_genres = st.sidebar.multiselect(
        "🎭 Primary Genres",
        options=all_genres,
        default=[],
        key="selected_genres"
    )

    # --- Apply all filters ---
    filtered_df = df.copy()

    if search_query:
        mask = (
            filtered_df['title'].str.contains(search_query, case=False, na=False) |
            filtered_df['director'].str.contains(search_query, case=False, na=False) |
            filtered_df['cast'].str.contains(search_query, case=False, na=False)
        )
        filtered_df = filtered_df[mask]

    if selected_type != "All":
        filtered_df = filtered_df[filtered_df['type'] == selected_type]

    if len(date_range) == 2:
        start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
        filtered_df = filtered_df[
            (filtered_df['date_added'].isna()) |
            ((filtered_df['date_added'] >= start_date) & (filtered_df['date_added'] <= end_date))
        ]

    filtered_df = filtered_df[
        (filtered_df['release_year'] >= year_range[0]) &
        (filtered_df['release_year'] <= year_range[1])
    ]

    if selected_ratings:
        filtered_df = filtered_df[filtered_df['rating'].isin(selected_ratings)]

    if selected_genres:
        filtered_df = filtered_df[filtered_df['primary_genre'].isin(selected_genres)]

    return filtered_df