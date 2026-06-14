import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import pandas as pd
import streamlit as st
import plotly.express as px
import folium

from streamlit_folium import st_folium

from config import *

from tracking.analytics import total_distance
from tracking.vehicle_stats import (
    estimate_speed,
    get_start_location,
    get_end_location,
    vehicle_health
)

from styles import load_css


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Smart Vehicle Guardian",
    page_icon="🚗",
    layout="wide"
)

# ==================================================
# CREATE FOLDERS
# ==================================================

os.makedirs(CHART_FOLDER, exist_ok=True)
os.makedirs(MAP_FOLDER, exist_ok=True)
os.makedirs(SCREENSHOT_FOLDER, exist_ok=True)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown(
    load_css(),
    unsafe_allow_html=True
)

# ==================================================
# HEADER
# ==================================================

st.markdown(
    """
    <div class='main-title'>
        🚗 Smart Vehicle Guardian
    </div>

    <div class='sub-title'>
        IoT Vehicle Tracking & Theft Prevention System
    </div>
    """,
    unsafe_allow_html=True
)

# ==================================================
# LOAD DATA
# ==================================================

if not os.path.exists(CSV_LOG):

    st.error(
        "Location history file not found."
    )

    st.stop()

df = pd.read_csv(CSV_LOG)

if len(df) == 0:

    st.warning(
        "No tracking records found."
    )

    st.stop()

latest = df.iloc[-1]

# ==================================================
# CALCULATIONS
# ==================================================

distance = total_distance(df)

speed = estimate_speed(df)

health = vehicle_health(
    latest["status"]
)

alert_count = len(
    df[df["alert"] != "NONE"]
)

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title(
    "🚗 Fleet Control"
)

st.sidebar.success(
    "System Online"
)

st.sidebar.markdown("---")

st.sidebar.write(
    f"Status: {latest['status']}"
)

st.sidebar.write(
    f"Health: {health}"
)

st.sidebar.write(
    f"Alerts: {alert_count}"
)

# ==================================================
# KPI SECTION
# ==================================================

st.markdown(
    "<div class='section-title'>📊 Fleet Overview</div>",
    unsafe_allow_html=True
)

row1_col1, row1_col2, row1_col3 = st.columns(3)

with row1_col1:
    st.metric(
        "Vehicle Status",
        latest["status"]
    )

with row1_col2:
    st.metric(
        "Distance Travelled",
        f"{distance:.2f} KM"
    )

with row1_col3:
    st.metric(
        "Vehicle Health",
        health
    )

row2_col1, row2_col2, row2_col3 = st.columns(3)

with row2_col1:
    st.metric(
        "Average Speed",
        f"{speed:.2f} KM/H"
    )

with row2_col2:
    st.metric(
        "Alerts",
        alert_count
    )

with row2_col3:
    st.metric(
        "Records",
        len(df)
    )

# ==================================================
# MAP SECTION
# ==================================================

st.markdown(
    "<div class='section-title'>🗺 Live Vehicle Tracking</div>",
    unsafe_allow_html=True
)

vehicle_map = folium.Map(
    location=[
        latest["latitude"],
        latest["longitude"]
    ],
    zoom_start=14
)

route_points = list(
    zip(
        df["latitude"],
        df["longitude"]
    )
)

folium.PolyLine(
    route_points,
    weight=5
).add_to(vehicle_map)

folium.Marker(
    [
        latest["latitude"],
        latest["longitude"]
    ],
    popup="Vehicle Location"
).add_to(vehicle_map)

vehicle_map.save(
    os.path.join(
        MAP_FOLDER,
        "vehicle_route.html"
    )
)

st_folium(
    vehicle_map,
    width=1400,
    height=500
)

# ==================================================
# ROUTE SUMMARY
# ==================================================

start_lat, start_lon = get_start_location(df)

end_lat, end_lon = get_end_location(df)

st.markdown(
    "<div class='section-title'>🛣 Route Summary</div>",
    unsafe_allow_html=True
)

route_col1, route_col2 = st.columns(2)

with route_col1:

    st.info(
        f"""
Start Location

Latitude : {start_lat}

Longitude : {start_lon}
"""
    )

with route_col2:

    st.info(
        f"""
Current Location

Latitude : {end_lat}

Longitude : {end_lon}
"""
    )

# ==================================================
# CHARTS
# ==================================================

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.markdown(
        "<div class='section-title'>📈 Movement Analytics</div>",
        unsafe_allow_html=True
    )

    df["record"] = range(
        1,
        len(df) + 1
    )

    movement_fig = px.line(
        df,
        x="record",
        y="latitude",
        title="Vehicle Latitude Movement"
    )

    st.plotly_chart(
        movement_fig,
        use_container_width=True
    )

    try:

        movement_fig.write_image(
            os.path.join(
                CHART_FOLDER,
                "movement_chart.png"
            )
        )

    except:
        pass

with chart_col2:

    st.markdown(
        "<div class='section-title'>🚨 Alert Analytics</div>",
        unsafe_allow_html=True
    )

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
            os.path.join(
                CHART_FOLDER,
                "alert_chart.png"
            )
        )

    except:
        pass

# ==================================================
# STATUS PANEL
# ==================================================

st.markdown(
    "<div class='section-title'>🚦 Vehicle Status</div>",
    unsafe_allow_html=True
)

if latest["status"] == THEFT:

    st.error(
        "🚨 Theft Detected! Vehicle left safe zone."
    )

elif latest["status"] == MOVING:

    st.warning(
        "🚗 Vehicle Currently Moving"
    )

else:

    st.success(
        "✅ Vehicle Safe"
    )

# ==================================================
# HISTORY TABLE
# ==================================================

st.markdown(
    "<div class='section-title'>📋 Location History</div>",
    unsafe_allow_html=True
)

st.dataframe(
    df,
    use_container_width=True
)

# ==================================================
# DOWNLOAD CSV
# ==================================================

csv_data = df.to_csv(
    index=False
)

st.download_button(
    label="📥 Download CSV",
    data=csv_data,
    file_name="vehicle_history.csv",
    mime="text/csv"
)

# ==================================================
# DOWNLOAD PDF
# ==================================================

pdf_file = os.path.join(
    PDF_FOLDER,
    "vehicle_tracking_report.pdf"
)

if os.path.exists(pdf_file):

    with open(
        pdf_file,
        "rb"
    ) as file:

        st.download_button(
            label="📄 Download PDF Report",
            data=file,
            file_name="vehicle_tracking_report.pdf",
            mime="application/pdf"
        )

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.caption(
    "Smart Vehicle Guardian | Final Portfolio Edition"
)