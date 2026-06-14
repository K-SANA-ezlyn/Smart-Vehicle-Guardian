import os
import pandas as pd
import streamlit as st
import plotly.express as px
import folium

from streamlit_folium import st_folium

import sys

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.append(project_root)

from tracking.analytics import total_distance

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Vehicle Guardian",
    page_icon="🚗",
    layout="wide"
)

# --------------------------------------------------
# CREATE OUTPUT DIRECTORIES
# --------------------------------------------------

os.makedirs("outputs/charts", exist_ok=True)
os.makedirs("outputs/maps", exist_ok=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

CSV_FILE = "reports/csv/location_history.csv"

if not os.path.exists(CSV_FILE):

    st.error("Tracking data not found.")
    st.stop()

df = pd.read_csv(CSV_FILE)

if len(df) == 0:

    st.warning("No tracking records available.")
    st.stop()

latest = df.iloc[-1]

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🚗 Fleet Control")

st.sidebar.info(
    """
Smart Vehicle Guardian

IoT Vehicle Tracking &
Theft Prevention System
"""
)

if latest["status"] == "THEFT DETECTED":

    st.sidebar.error("🚨 Theft Detected")

else:

    st.sidebar.success("✅ Vehicle Safe")

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🚗 Smart Vehicle Guardian")

st.markdown("---")

# --------------------------------------------------
# ANALYTICS
# --------------------------------------------------

distance = total_distance(df)

alert_count = len(
    df[df["alert"] != "NONE"]
)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Status",
    latest["status"]
)

col2.metric(
    "Latitude",
    round(float(latest["latitude"]), 5)
)

col3.metric(
    "Longitude",
    round(float(latest["longitude"]), 5)
)

col4.metric(
    "Distance (KM)",
    distance
)

col5.metric(
    "Alerts",
    alert_count
)

# --------------------------------------------------
# MAP
# --------------------------------------------------

st.subheader("🗺 Live Vehicle Route")

vehicle_map = folium.Map(
    location=[
        latest["latitude"],
        latest["longitude"]
    ],
    zoom_start=14
)

folium.Marker(
    [
        latest["latitude"],
        latest["longitude"]
    ],
    popup="Current Vehicle Position",
    tooltip="Vehicle"
).add_to(vehicle_map)

route_points = list(
    zip(
        df["latitude"],
        df["longitude"]
    )
)

folium.PolyLine(
    route_points,
    weight=4
).add_to(vehicle_map)

vehicle_map.save(
    "outputs/maps/vehicle_route.html"
)

st_folium(
    vehicle_map,
    width=1200,
    height=500
)

# --------------------------------------------------
# CHARTS
# --------------------------------------------------

left, right = st.columns(2)

# Movement Chart

with left:

    st.subheader("📈 Vehicle Movement")

    df["record"] = range(
        1,
        len(df) + 1
    )

    movement_fig = px.line(
        df,
        x="record",
        y="latitude",
        title="Latitude Movement Trend"
    )

    st.plotly_chart(
        movement_fig,
        use_container_width=True
    )

    try:
        movement_fig.write_image(
            "outputs/charts/movement_chart.png"
        )
    except:
        pass

# Alert Chart

with right:

    st.subheader("🚨 Alert Analysis")

    alert_df = (
        df["alert"]
        .value_counts()
        .reset_index()
    )

    alert_df.columns = [
        "Alert",
        "Count"
    ]

    alert_fig = px.bar(
        alert_df,
        x="Alert",
        y="Count",
        title="Alert Summary"
    )

    st.plotly_chart(
        alert_fig,
        use_container_width=True
    )

    try:
        alert_fig.write_image(
            "outputs/charts/alert_chart.png"
        )
    except:
        pass

# --------------------------------------------------
# ALERT STATUS
# --------------------------------------------------

st.subheader("🚦 Vehicle Status")

if latest["status"] == "THEFT DETECTED":

    st.error(
        "🚨 Theft Alert: Vehicle has exited the safe geofence zone."
    )

else:

    st.success(
        "✅ Vehicle operating within safe limits."
    )

# --------------------------------------------------
# LOCATION HISTORY
# --------------------------------------------------

st.subheader("📋 Location History")

st.dataframe(
    df,
    use_container_width=True
)

# --------------------------------------------------
# DOWNLOAD CSV
# --------------------------------------------------

csv_data = df.to_csv(
    index=False
)

st.download_button(
    label="📥 Download Vehicle History CSV",
    data=csv_data,
    file_name="vehicle_history.csv",
    mime="text/csv"
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Smart Vehicle Guardian | IoT Vehicle Tracking & Theft Prevention System"
)