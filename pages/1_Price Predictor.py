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

st.set_page_config(page_title="Price Predictor")

# property_type	sector	bedRoom	bathroom
# balcony	agePossession	built_up_area	servant room
# store room	furnishing_type	luxury_category	floor_category


with open('datasets/df.pkl', 'rb') as file:
    df = pickle.load(file)

with open('datasets/pipeline.pkl', 'rb') as file:
    pipeline = pickle.load(file)

st.header("Enter your inputs")

# property_type
property_type = st.selectbox('Property Type',['flat','house'])

# sector
sector = st.selectbox('Select',sorted(df['sector'].unique().tolist()))

#bedRoom
bedrooms = float(st.selectbox('Number of Bedroom',sorted(df['bedRoom'].unique().tolist())))

#Bathroom
bathroom = float(st.selectbox('Number of Bathroom',sorted(df['bathroom'].unique().tolist())))

#balcony
balcony = st.selectbox('Balconies',sorted(df['balcony'].unique().tolist()))

#agePossession
property_age = st.selectbox('Property Age',sorted(df['agePossession'].unique().tolist()))

#built_up_area
built_up_area = float(st.number_input('Built Up Area',))

#servant_room
servant_room = st.selectbox('Servant Room', ['No', 'Yes'])
servant_room = 1.0 if servant_room == 'Yes' else 0.0

#store_room
store_room = st.selectbox('Store Room', ['No', 'Yes'])
store_room = 1.0 if store_room == 'Yes' else 0.0

#furnishing_type
furnishing_type = st.selectbox('Furnishing Type',sorted(df['furnishing_type'].unique().tolist()))

#luxury_category
luxury_category = st.selectbox('Luxury Category',sorted(df['luxury_category'].unique().tolist()))

#floor_category
floor_category = st.selectbox('Floor Category',sorted(df['floor_category'].unique().tolist()))

if st.button('Predict'):

    # form a dataframe
    data = [[property_type, sector , bedrooms, bathroom, balcony, property_age, built_up_area, servant_room, store_room, furnishing_type, luxury_category, floor_category]]
    columns = ['property_type', 'sector', 'bedRoom', 'bathroom', 'balcony',
               'agePossession', 'built_up_area', 'servant room', 'store room',
               'furnishing_type', 'luxury_category', 'floor_category']

    # Convert to DataFrame
    one_df = pd.DataFrame(data, columns=columns)

    #st.dataframe(one_df)

    #predict
    base_price = np.expm1(pipeline.predict(one_df))[0]
    low = base_price - 0.22
    high = base_price + 0.22

    #display
    st.text("The price of the flat is between {} Cr and {} Cr".format(round(low,2), round(high,2)))