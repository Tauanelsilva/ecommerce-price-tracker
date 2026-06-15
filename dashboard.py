import streamlit as st
import pandas as pd
import sqlite3

# Page Configuration
st.set_page_config(page_title="E-Commerce Analytics", page_icon="📊", layout="wide")

st.title("📊 E-Commerce Price Tracker & Analytics")
st.markdown("""
This dashboard visualizes data scraped from an e-commerce platform. It provides insights into product pricing, stock availability, and ratings.
""")

# Database Connection
@st.cache_data(ttl=60)
def load_data():
    try:
        conn = sqlite3.connect("ecommerce_data.db")
        df = pd.read_sql_query("SELECT * FROM products", conn)
        conn.close()
        return df
    except sqlite3.OperationalError:
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.warning("No data found! Please run `python scraper.py` first to collect data.")
else:
    # Convert timestamp to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Top level metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Products Scraped", len(df))
    with col2:
        st.metric("Average Price", f"£{df['price'].mean():.2f}")
    with col3:
        highest_price = df['price'].max()
        st.metric("Highest Price", f"£{highest_price:.2f}")

    st.markdown("---")

    # Layout for charts
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("💰 Price Distribution")
        st.bar_chart(df.set_index('title')['price'].head(20))

    with chart_col2:
        st.subheader("⭐ Ratings Overview")
        rating_counts = df['rating'].value_counts()
        st.line_chart(rating_counts)

    st.markdown("---")
    
    st.subheader("📋 Raw Data Explorer")
    # Filters
    min_price, max_price = st.slider(
        "Filter by Price Range (£)", 
        float(df['price'].min()), 
        float(df['price'].max()), 
        (float(df['price'].min()), float(df['price'].max()))
    )

    filtered_df = df[(df['price'] >= min_price) & (df['price'] <= max_price)]
    st.dataframe(filtered_df[['title', 'price', 'availability', 'rating', 'timestamp']], use_container_width=True)

    st.caption("Data is stored locally in SQLite and updated upon running the scraper script.")
