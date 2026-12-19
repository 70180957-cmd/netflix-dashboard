import streamlit as st
from filters import load_and_clean_data, apply_filters
import charts

# Page config
st.set_page_config(
    page_title="Netflix Movies & TV Shows Dashboard",
    page_icon="🎬",
    layout="wide"
)

# Header
st.title("🎬 Netflix Movies & TV Shows Analytics Dashboard")
st.markdown(
    "Explore trends, ratings, genres, and content growth across the Netflix catalog. "
    "Use the **sidebar filters** to dynamically update **all KPIs and charts**."
)

# Load data
try:
    df = load_and_clean_data("data/netflix_titles.csv")
except FileNotFoundError:
    st.error("⚠️ `data/netflix_titles.csv` file not found! Please download the Netflix dataset from Kaggle and place it inside the `data/` folder.")
    st.stop()

# Apply filters
filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No records match your current filters. Click **Reset / Clear Filters** in the sidebar.")
    st.stop()

# KPI Cards
st.subheader("📌 Key Performance Indicators")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Titles", f"{len(filtered_df):,}")
kpi2.metric("Movies", f"{(filtered_df['type'] == 'Movie').sum():,}")
kpi3.metric("TV Shows", f"{(filtered_df['type'] == 'TV Show').sum():,}")
kpi4.metric("Avg Release Year", f"{int(filtered_df['release_year'].mean())}")

st.markdown("---")

# Section 1: Overview & Distributions
st.subheader("📊 Section 1: Content Overview & Distributions")
col1, col2 = st.columns(2)
with col1:
    st.pyplot(charts.plot_pie_type(filtered_df))
with col2:
    st.pyplot(charts.plot_histogram_year(filtered_df))

# Section 2: Trends Over Time
st.subheader("📈 Section 2: Trends Over Time")
col3, col4 = st.columns(2)
with col3:
    st.pyplot(charts.plot_line_trend(filtered_df))
with col4:
    st.pyplot(charts.plot_area_cumulative(filtered_df))

# Section 3: Categories & Countries
st.subheader("🌍 Section 3: Countries & Ratings")
col5, col6 = st.columns(2)
with col5:
    st.pyplot(charts.plot_bar_countries(filtered_df))
with col6:
    st.pyplot(charts.plot_count_ratings(filtered_df))

# Section 4: Relationships & Correlations
st.subheader("🔗 Section 4: Relationships & Correlations")
col7, col8 = st.columns(2)
with col7:
    st.pyplot(charts.plot_scatter_year_duration(filtered_df))
with col8:
    st.pyplot(charts.plot_heatmap_corr(filtered_df))

# Section 5: Spread & Density
st.subheader("📦 Section 5: Spread, Outliers & Density")
col9, col10 = st.columns(2)
with col9:
    st.pyplot(charts.plot_box_release_year(filtered_df))
with col10:
    st.pyplot(charts.plot_violin_duration(filtered_df))

# Raw Data Preview
with st.expander("🗂️ View Filtered Data Table"):
    st.dataframe(filtered_df, use_container_width=True)