# 🚗 Smart Vehicle Guardian

### IoT Vehicle Tracking & Theft Prevention System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![IoT](https://img.shields.io/badge/IoT-Vehicle%20Tracking-green)
![GPS](https://img.shields.io/badge/GPS-Geofencing-orange)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 Project Overview

Smart Vehicle Guardian is an IoT-based Vehicle Tracking and Theft Prevention System designed to monitor vehicle movement in real time, detect unauthorized movement using geofencing, generate alerts, and visualize vehicle routes through an interactive dashboard.

The project simulates a GPS-enabled vehicle tracking environment and demonstrates how modern fleet management and anti-theft systems operate in logistics, ride-sharing, and personal vehicle security applications.

---

## 🎯 Problem Statement

Vehicle theft and unauthorized vehicle usage remain major concerns worldwide.

Traditional vehicle monitoring systems often lack:

* Real-time tracking
* Geofence-based monitoring
* Theft alerts
* Route visualization
* Historical movement analysis

This project addresses these challenges through GPS simulation, geofence monitoring, alert generation, and dashboard-based visualization.

---

## 🚀 Features

### Vehicle Tracking

* Real-time GPS coordinate simulation
* Continuous vehicle location monitoring
* Route visualization

### Theft Prevention

* Geofence-based security monitoring
* Theft detection when vehicle exits safe zone
* Alert generation

### Analytics

* Distance travelled calculation
* Speed estimation
* Vehicle health monitoring
* Route history analysis

### Dashboard

* Interactive vehicle map
* Route tracking
* Movement analytics
* Alert analytics
* CSV export
* PDF report integration

---

## 🏗 System Architecture

```text
GPS Simulator
      ↓
Tracking Engine
      ↓
Geofence Detection
      ↓
Alert Manager
      ↓
CSV Logging
      ↓
Streamlit Dashboard
      ↓
Reports & Analytics
```

### Architecture Diagram

```mermaid
flowchart TD

A[GPS Simulator]
--> B[Tracking Engine]

B --> C[Geofence Detection]

C --> D[Alert Manager]

D --> E[CSV Logger]

E --> F[Streamlit Dashboard]

F --> G[Movement Analytics]

F --> H[Alert Analytics]

F --> I[PDF Reports]
```

---

## 🧰 Technologies Used

### Programming

* Python

### Dashboard

* Streamlit
* Plotly
* Folium

### Data Handling

* Pandas
* CSV

### Reporting

* ReportLab

### IoT Concepts

* GPS Tracking
* Geofencing
* Theft Detection
* Fleet Monitoring

---

## 📂 Project Structure

```text
Smart-Vehicle-Guardian/

├── config.py

├── simulation/
│   └── gps_simulator.py

├── tracking/
│   ├── analytics.py
│   ├── vehicle_stats.py
│   ├── geofence.py
│   └── alert_manager.py

├── dashboard/
│   ├── styles.py
│   └── dashboard_final.py

├── reports/
│   ├── csv/
│   ├── pdf/
│   └── generate_report.py

├── outputs/
│   ├── charts/
│   ├── maps/
│   └── screenshots/

├── images/

├── requirements.txt

└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Smart-Vehicle-Guardian.git

cd Smart-Vehicle-Guardian
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Execution

### Step 1: Run Vehicle Simulation

```bash
python simulation/gps_simulator.py
```

This generates:

```text
reports/csv/location_history.csv
```

---

### Step 2: Launch Dashboard

```bash
streamlit run dashboard/dashboard_final.py
```

Dashboard Features:

* Fleet Overview
* Vehicle Health
* Distance Travelled
* Speed Estimation
* Interactive Map
* Alert Analytics
* Movement Analytics

---

### Step 3: Generate PDF Report

```bash
python reports/generate_report.py
```

Generated file:

```text
reports/pdf/vehicle_tracking_report.pdf
```

---

## 📊 Dashboard Modules

### Fleet Overview

Displays:

* Vehicle Status
* Distance Travelled
* Vehicle Health
* Average Speed
* Alert Count
* Record Count

### Live Vehicle Tracking

Interactive map displaying:

* Current vehicle location
* Route path
* Tracking history

### Movement Analytics

Visualizes:

* Latitude movement trend
* Vehicle route behavior

### Alert Analytics

Displays:

* Theft alerts
* Alert frequency
* Security events

---

## 📷 Screenshots

### Dashboard

```text
images/dashboard_home.png
```

### Vehicle Tracking Map

```text
images/dashboard_map.png
```

### Movement Analytics

```text
images/movement_chart.png
```

### Alert Analytics

```text
images/alert_chart.png
```

### PDF Report

```text
images/pdf_report.png
```

---

## 🔐 Theft Detection Logic

The system continuously compares the current vehicle location with the predefined safe zone.

If:

```text
Distance from Safe Zone > Geofence Radius
```

Then:

```text
Status = THEFT DETECTED
Alert = THEFT ALERT
```

---

## 🌍 Real World Applications

### Logistics Companies

* Fleet Monitoring
* Route Tracking
* Driver Monitoring

### Ride Sharing Platforms

* Uber
* Ola
* Rapido

### Educational Institutions

* School Bus Tracking

### Personal Vehicles

* Anti-Theft Monitoring
* Vehicle Recovery Assistance

### Delivery Services

* Last-Mile Delivery Tracking

---

## 📈 Future Enhancements

* ESP32 Hardware Integration
* GPS Module Integration
* GSM Notifications
* MQTT Communication
* Node-RED Dashboard
* Cloud Deployment
* Mobile Application
* Real-Time Live Tracking
* AI-Based Route Prediction

---

## 🎓 Learning Outcomes

Through this project, the following concepts are demonstrated:

* IoT System Design
* GPS Tracking
* Geofencing
* Data Analytics
* Dashboard Development
* Report Generation
* Vehicle Security Systems

---

## 👨‍💻 Author

Khadeejath Sana

IoT & Embedded Systems Enthusiast

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

📢 Share with others

---

### Thank You

Smart Vehicle Guardian demonstrates how modern IoT technologies can be applied to vehicle security, fleet management, and real-time monitoring systems.
