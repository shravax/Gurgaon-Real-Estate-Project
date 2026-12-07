import streamlit as st
import pickle
import pandas as pd
import numpy as np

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

st.set_page_config(page_title="Recommend Apartments")


@st.cache_data
def load_data():
    location_df = pickle.load(open('datasets/location_distance.pkl', 'rb'))
    names = pickle.load(open('datasets/location_names.pkl', 'rb'))
    combined = pickle.load(open('datasets/combined_similarity.pkl', 'rb'))
    return location_df, names, combined


location_df, names, combined = load_data()

# safety check: matrix rows must match the names list
assert combined.shape[0] == len(names), "combined_similarity.pkl and location_names.pkl are out of sync"

name_to_idx = {n: i for i, n in enumerate(names)}


def recommend_properties_with_scores(property_name, top_n=5):
    i = name_to_idx[property_name]

    order = np.argsort(-combined[i])
    order = order[order != i][:top_n]          # drop the property itself

    return pd.DataFrame({
        'PropertyName': [names[j] for j in order],
        'SimilarityScore': combined[i][order].round(3),
    })


# ---------------- Location search ----------------
st.title("Select Location and Radius")

selected_location = st.selectbox(
    'Location',
    sorted(location_df.columns.to_list()),
    format_func=lambda x: x.title(),           # landmark names are stored lowercase
)

radius = st.number_input('Radius in KMs', min_value=0.1, value=2.0, step=0.5)

if st.button('Search'):
    nearby = location_df[selected_location].dropna()
    nearby = nearby[nearby < radius * 1000].sort_values()

    if nearby.empty:
        st.warning('No apartments found within this radius.')
    else:
        result_df = pd.DataFrame({
            'Apartment': nearby.index,
            'Distance (km)': (nearby.values / 1000).round(2),
        })
        st.dataframe(result_df, use_container_width=True, hide_index=True)


# ---------------- Recommender ----------------
st.title("Recommend Appartments")

selected_appartment = st.selectbox('Select an appartment', sorted(names))
top_n = st.slider('Number of recommendations', 5, 30, 5)

if st.button('Recommend'):
    recommendation_df = recommend_properties_with_scores(selected_appartment, top_n)
    st.dataframe(recommendation_df, use_container_width=True, hide_index=True)