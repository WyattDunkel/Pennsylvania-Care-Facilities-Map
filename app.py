import streamlit as st

st.title("KinNect Map App")

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Pennsylvania Care Facilities Map",
    page_icon="🗺️",
    layout="wide"
)

st.title("🗺️ Care Facilities Map")

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_excel("locations.xlsx")  # must be in same folder as app.py
    return df

df = load_data()

# -----------------------------
# DEBUG (optional but useful)
# -----------------------------
st.write("Rows:", df.shape[0])
st.write("Columns:", list(df.columns))

# -----------------------------
# CLEAN DATA
# -----------------------------
df = df.dropna(subset=["latitude", "longitude"]).copy()

# -----------------------------
# MAP
# -----------------------------
fig = px.scatter_geo(
    df,
    lat="latitude",
    lon="longitude",
    scope="usa",
    hover_data=["Facility_Name", "address_clean"],
    color="Ownership_type",
    size="Beds",
    size_max=10,
    opacity=0.6
)

fig.update_geos(
    fitbounds="locations",
    showcoastlines=True,
    coastlinecolor="Black",
    showland=True,
    landcolor="papayawhip",
    showocean=True,
    oceancolor="LightBlue",
    showsubunits=True,
    subunitcolor="black"
)

# -----------------------------
# STAR POINT (your highlighted location)
# -----------------------------
fig.add_trace(
    go.Scattergeo(
        lat=[40.9645],
        lon=[-76.8844],
        mode="markers",
        marker=dict(symbol="star", size=14, color="firebrick"),
        name="Lewisburg, PA"
    )
)

# -----------------------------
# DISPLAY MAP
# -----------------------------
st.plotly_chart(fig, use_container_width=True)