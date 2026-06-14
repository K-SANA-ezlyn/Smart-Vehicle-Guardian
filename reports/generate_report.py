import os
import sys
import pandas as pd

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.append(project_root)

from tracking.analytics import total_distance

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet

# ----------------------------------------
# FILE PATHS
# ----------------------------------------

CSV_FILE = "reports/csv/location_history.csv"

PDF_FILE = "reports/pdf/vehicle_tracking_report.pdf"

MOVEMENT_CHART = "outputs/charts/movement_chart.png"

ALERT_CHART = "outputs/charts/alert_chart.png"

# ----------------------------------------
# LOAD DATA
# ----------------------------------------

df = pd.read_csv(CSV_FILE)

latest = df.iloc[-1]

distance = total_distance(df)

alert_count = len(
    df[df["alert"] != "NONE"]
)

# ----------------------------------------
# PDF DOCUMENT
# ----------------------------------------

os.makedirs(
    "reports/pdf",
    exist_ok=True
)

doc = SimpleDocTemplate(
    PDF_FILE
)

styles = getSampleStyleSheet()

elements = []

# ----------------------------------------
# TITLE
# ----------------------------------------

elements.append(
    Paragraph(
        "Smart Vehicle Guardian",
        styles["Title"]
    )
)

elements.append(
    Paragraph(
        "IoT Vehicle Tracking & Theft Prevention System",
        styles["Heading2"]
    )
)

elements.append(
    Spacer(1, 20)
)

# ----------------------------------------
# SUMMARY
# ----------------------------------------

elements.append(
    Paragraph(
        "Vehicle Summary",
        styles["Heading1"]
    )
)

elements.append(
    Paragraph(
        f"Current Status: {latest['status']}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Latitude: {latest['latitude']}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Longitude: {latest['longitude']}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Total Alerts: {alert_count}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Distance Travelled: {distance} KM",
        styles["BodyText"]
    )
)

elements.append(
    Spacer(1, 20)
)

# ----------------------------------------
# MOVEMENT CHART
# ----------------------------------------

if os.path.exists(MOVEMENT_CHART):

    elements.append(
        Paragraph(
            "Vehicle Movement Analysis",
            styles["Heading1"]
        )
    )

    elements.append(
        Image(
            MOVEMENT_CHART,
            width=450,
            height=250
        )
    )

    elements.append(
        Spacer(1, 20)
    )

# ----------------------------------------
# ALERT CHART
# ----------------------------------------

if os.path.exists(ALERT_CHART):

    elements.append(
        Paragraph(
            "Alert Analysis",
            styles["Heading1"]
        )
    )

    elements.append(
        Image(
            ALERT_CHART,
            width=450,
            height=250
        )
    )

# ----------------------------------------
# LOCATION SUMMARY
# ----------------------------------------

elements.append(
    PageBreak()
)

elements.append(
    Paragraph(
        "Location History Summary",
        styles["Heading1"]
    )
)

elements.append(
    Paragraph(
        f"Total Records: {len(df)}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Start Latitude: {df.iloc[0]['latitude']}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Start Longitude: {df.iloc[0]['longitude']}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"End Latitude: {latest['latitude']}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"End Longitude: {latest['longitude']}",
        styles["BodyText"]
    )
)

# ----------------------------------------
# GENERATE PDF
# ----------------------------------------

doc.build(elements)

print(
    f"\nPDF Report Generated Successfully:\n{PDF_FILE}"
)