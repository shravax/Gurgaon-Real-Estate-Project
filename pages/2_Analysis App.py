
import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import seaborn as sns
import json
import re

#------------------------BG image------------------------------------------------------------


#------------------------BG image------------------------------------------------------------



#------------------------Fomt changing------------------------------------------------------------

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

#------------------------Font Changing ------------------------------------------------------------

st.set_page_config(page_title='Plotting Demo')

st.title('Analytics')

# Load dataset
new_df = pd.read_csv('datasets/data_viz1.csv')
feature_text = pickle.load(open('datasets/feature_text.pkl', 'rb'))


# Group by sector
group_df = new_df.groupby('sector').mean(numeric_only=True)[
    ['price', 'price_per_sqft', 'built_up_area', 'latitude', 'longitude']
]

st.header('Sector Price per sqft Geomap')
fig, ax = plt.subplots(figsize=(8, 8), facecolor=None)
# Create scatter map
fig = px.scatter_mapbox(
    group_df,
    lat="latitude",
    lon="longitude",
    color="price_per_sqft",
    size="built_up_area",
    color_continuous_scale=px.colors.cyclical.IceFire,
    zoom=10,
    mapbox_style="open-street-map",
    width=1200,
    height=700,
    hover_name=group_df.index
)

# Display map in Streamlit
st.plotly_chart(fig, use_container_width=True)

#------------------------GeoJson------------------------------------------------------------



st.header('Sector Price per sqft Geomap')

@st.cache_data
def load_geojson():
    with open('datasets/gurugram_sectors.geojson') as f:
        return json.load(f)

geojson = load_geojson()

# Build a key that matches the GeoJSON: 'sector 36' -> '36', 'sector 3a' -> '3A'
def sector_key(s):
    s = str(s).lower().replace('sector', '').strip()
    return re.sub(r'\s+', '', s).upper()

map_df = group_df.reset_index()
map_df['sector_key'] = map_df['sector'].apply(sector_key)

fig = px.choropleth_map(
    map_df,
    geojson=geojson,
    locations='sector_key',
    featureidkey='properties.sector',
    color='price_per_sqft',
    color_continuous_scale='YlOrRd',
    center={'lat': 28.45, 'lon': 77.03},
    zoom=10,
    opacity=0.7,
    map_style='open-street-map',
    hover_name='sector',
    hover_data={'sector_key': False, 'price': ':.2f', 'built_up_area': ':.0f'},
    height=700
)
fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
st.plotly_chart(fig, use_container_width=True)

# Debug: sectors in your data that have no polygon
missing = set(map_df['sector_key']) - {f['properties']['sector'] for f in geojson['features']}
if missing:
    st.caption(f"No boundary found for: {', '.join(sorted(missing))}")

#------------------------GeoJson------------------------------------------------------------

st.header('Feature WordCloud')

wordcloud = WordCloud(
    width=800,
    height=800,
    background_color='white',
    stopwords=set(['s']),
    min_font_size=10
).generate(feature_text)

fig, ax = plt.subplots(figsize=(8, 8), facecolor=None)

ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")

plt.tight_layout(pad=0)

st.pyplot(fig)

st.header('Area VS Price')

property_type = st.selectbox('Select Property Type', ['flat','house'])
if property_type == 'house':
    fig1 = px.scatter(
        new_df[new_df['property_type']=='house'],
        x="built_up_area",
        y="price",
        color="bedRoom",
        title="Area Vs Price"
    )

    # Set X-axis range from 0 to 13,000
    fig1.update_xaxes(range=[0, 13000])

    # Display in Streamlit
    st.plotly_chart(fig1, use_container_width=True)
else:
    fig1 = px.scatter(
        new_df[new_df['property_type'] == 'flat'],
        x="built_up_area",
        y="price",
        color="bedRoom",
        title="Area Vs Price"
    )

    # Set X-axis range from 0 to 13,000
    fig1.update_xaxes(range=[0, 13000])

    # Display in Streamlit
    st.plotly_chart(fig1, use_container_width=True)

st.header('BHK Pie Chart')

sector_options = new_df['sector'].unique().tolist()
sector_options.insert(0,'overall')

selected_sector = st.selectbox('Select Sector',sector_options)

if selected_sector == 'overall':
    fig2 = px.pie(
            new_df,
            names='bedRoom')

    st.plotly_chart(fig2, use_container_width=True)
else:
    fig2 = px.pie(
        new_df[new_df['sector'] == selected_sector],
        names='bedRoom')

    st.plotly_chart(fig2, use_container_width=True)

st.header('Side By Side BHK Price Comparison')

st.header('Side By Side Distplot for property type')

fig4, ax = plt.subplots(figsize=(10, 4))
sns.kdeplot(
    new_df[new_df['property_type'] == 'house']['price'],
    fill=True, cut=3, color='tab:blue', label='House', alpha=0.4, ax=ax
)
sns.kdeplot(
    new_df[new_df['property_type'] == 'flat']['price'],
    fill=True, cut=3, color='tab:orange', label='Flat', alpha=0.4, ax=ax
)
ax.set_xlim(left=0)
ax.set_ylim(bottom=0)
ax.set_xlabel('Price (Cr)')
ax.set_ylabel('Density')
ax.set_title('Price Distribution: House vs Flat')
ax.legend()
st.pyplot(fig4)

# ---------- NEW VISUALIZATIONS ----------

st.header('Top & Bottom Sectors by Price per sqft')
sector_pps = (
    new_df.groupby('sector')['price_per_sqft'].mean().sort_values(ascending=False)
)
top_n = st.slider('Number of sectors', 5, 20, 10)

col1, col2 = st.columns(2)
with col1:
    fig5 = px.bar(
        sector_pps.head(top_n).reset_index(),
        x='price_per_sqft', y='sector', orientation='h',
        title=f'Top {top_n} Most Expensive Sectors'
    )
    fig5.update_yaxes(autorange='reversed')
    st.plotly_chart(fig5, use_container_width=True)
with col2:
    fig6 = px.bar(
        sector_pps.tail(top_n).reset_index(),
        x='price_per_sqft', y='sector', orientation='h',
        title=f'Top {top_n} Most Affordable Sectors'
    )
    st.plotly_chart(fig6, use_container_width=True)

st.header('Price per sqft: House vs Flat')
fig7 = px.violin(
    new_df, x='property_type', y='price_per_sqft',
    color='property_type', box=True, points=False
)
st.plotly_chart(fig7, use_container_width=True)

st.header('Built-up Area Distribution')
fig8 = px.histogram(
    new_df[new_df['built_up_area'] < 13000],
    x='built_up_area', color='property_type',
    nbins=50, barmode='overlay', opacity=0.6, marginal='box'
)
st.plotly_chart(fig8, use_container_width=True)

st.header('BHK Count by Property Type')
bhk_counts = (
    new_df[new_df['bedRoom'] <= 6]
    .groupby(['bedRoom', 'property_type']).size().reset_index(name='count')
)
fig9 = px.bar(
    bhk_counts, x='bedRoom', y='count',
    color='property_type', barmode='group'
)
st.plotly_chart(fig9, use_container_width=True)

st.header('Sector-wise Average Price Trend by BHK')
heat_df = (
    new_df[new_df['bedRoom'] <= 4]
    .pivot_table(index='sector', columns='bedRoom', values='price', aggfunc='mean')
)
fig10 = px.imshow(
    heat_df, aspect='auto', color_continuous_scale='Viridis',
    labels=dict(x='BHK', y='Sector', color='Avg Price (Cr)')
)
fig10.update_layout(height=900)
st.plotly_chart(fig10, use_container_width=True)

st.header('Correlation Heatmap')
corr = new_df[['price', 'price_per_sqft', 'built_up_area', 'bedRoom']].corr()
fig11 = px.imshow(corr, text_auto='.2f', color_continuous_scale='RdBu_r', zmin=-1, zmax=1)
st.plotly_chart(fig11, use_container_width=True)

c1, c2, c3 = st.columns(3)
c1.metric('Total Listings', f"{len(new_df):,}")
c2.metric('Avg Price (Cr)', f"{new_df['price'].mean():.2f}")
c3.metric('Avg Price/sqft', f"{new_df['price_per_sqft'].mean():,.0f}")