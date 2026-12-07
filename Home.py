import streamlit as st
import pandas as pd

st.set_page_config(page_title="Gurgaon Real Estate Analytics", page_icon="🏠")

# ---------------- Font ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"], .stApp, .stMarkdown, .stSelectbox, .stMetric,
button, input, label, p, h1, h2, h3, h4, h5, h6 {
    font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', sans-serif !important;
}
.js-plotly-plot .plotly text {
    font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', sans-serif !important;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_stats():
    try:
        d = pd.read_csv('datasets/data_viz1.csv')
        return len(d), d['sector'].nunique(), d['price'].mean(), d['price_per_sqft'].mean()
    except Exception:
        return None


def safe_link(path, label, icon):
    # falls back to plain text if the page file name doesn't match
    try:
        st.page_link(path, label=label, icon=icon)
    except Exception:
        st.caption(f"Open **{label}** from the sidebar")


# ---------------- Hero ----------------
st.title("🏠 Gurgaon Real Estate Analytics")
st.markdown("##### Explore prices, estimate property value and find similar apartments, all for **Gurgaon (Gurugram)**.")

stats = load_stats()
if stats:
    total, sectors, avg_price, avg_pps = stats
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Listings", f"{total:,}")
    c2.metric("Sectors", f"{sectors}")
    c3.metric("Avg Price (Cr)", f"{avg_price:.2f}")
    c4.metric("Avg Price/sqft", f"₹{avg_pps:,.0f}")

st.divider()

# ---------------- About ----------------
st.header("About this website")
st.write(
    "This app turns Gurgaon property listings into simple, interactive tools. "
    "Whether you are a buyer comparing sectors or just curious about the market, "
    "you can see how prices vary across the city, get an estimated price for a property "
    "and discover apartments similar to the one you like."
)
st.info("📍 **Scope:** this website covers **Gurgaon (Gurugram) real estate only**. "
        "Other cities are not included.")

# ---------------- Tools ----------------
st.header("Tools")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.subheader("💰 Price Predictor")
        st.write(
            "Enter property details (type, sector, bedrooms, bathrooms, balconies, age, "
            "built-up area, furnishing and more) and get an **estimated price range in crores**."
        )
        safe_link("pages/1_Price Predictor.py", "Open Price Predictor", "💰")

with col2:
    with st.container(border=True):
        st.subheader("📊 Analysis App")
        st.write(
            "Visual market overview: **sector price map**, price per sqft by sector, "
            "area vs price, BHK split, price distribution of houses vs flats, "
            "feature word cloud and correlations."
        )
        safe_link("pages/2_Analysis App.py", "Open Analysis App", "📊")

with col3:
    with st.container(border=True):
        st.subheader("🏢 Recommend Apartments")
        st.write(
            "Find apartments **within a radius of a landmark**, or pick an apartment and get "
            "**similar ones** based on facilities, price, area, BHK and location."
        )
        safe_link("pages/3_Recommend Apartments.py", "Open Recommender", "🏢")

st.divider()

# ---------------- How to use ----------------
st.header("How to use")
st.markdown("""
1. Open **Analysis App** to understand prices across sectors.
2. Use **Price Predictor** to estimate the value of a specific property.
3. Use **Recommend Apartments** to shortlist similar options near the places you care about.
""")

# ---------------- Disclaimer + author ----------------
st.caption(
    "Disclaimer: prices are model estimates based on listing data and are indicative only, "
    "not an official valuation or financial advice."
)

st.divider()
st.markdown("**Author:** Shravan Aldar")