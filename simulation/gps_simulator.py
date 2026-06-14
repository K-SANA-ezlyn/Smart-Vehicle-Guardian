import sys
import os

project_root = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

if project_root not in sys.path:
    sys.path.insert(0, project_root)

import csv
import random
import time

from datetime import datetime

from tracking.geofence import inside_geofence
from tracking.alert_manager import generate_alert

from config import *

CSV_FILE = "reports/csv/location_history.csv"


# ------------------------------------
# CREATE CSV
# ------------------------------------

def create_csv():

    os.makedirs(
        "reports/csv",
        exist_ok=True
    )

    with open(
        CSV_FILE,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "timestamp",
            "latitude",
            "longitude",
            "status",
            "alert"
        ])


# ------------------------------------
# LOG RECORD
# ------------------------------------

def save_record(
    timestamp,
    lat,
    lon,
    status,
    alert
):

    with open(
        CSV_FILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            timestamp,
            lat,
            lon,
            status,
            alert
        ])


# ------------------------------------
# VEHICLE MOVEMENT
# ------------------------------------

def move_vehicle(
    lat,
    lon,
    step=0.00025
):

    lat += random.uniform(
        -step,
        step
    )

    lon += random.uniform(
        -step,
        step
    )

    return lat, lon


# ------------------------------------
# SIMULATION
# ------------------------------------

def simulate_vehicle():

    create_csv()

    lat = SAFE_LATITUDE
    lon = SAFE_LONGITUDE

    print("\nVehicle Simulation Started\n")

    for i in range(40):

        # --------------------------------
        # PHASE 1
        # PARKED
        # --------------------------------

        if i < 5:

            status = "PARKED"

        # --------------------------------
        # PHASE 2
        # SLOW MOVEMENT
        # --------------------------------

        elif i < 15:

            lat, lon = move_vehicle(
                lat,
                lon,
                0.00015
            )

            status = "MOVING"

        # --------------------------------
        # PHASE 3
        # NORMAL DRIVING
        # --------------------------------

        elif i < 25:

            lat, lon = move_vehicle(
                lat,
                lon,
                0.00030
            )

            status = "MOVING"

        # --------------------------------
        # PHASE 4
        # TRAFFIC STOP
        # --------------------------------

        elif i < 30:

            status = "PARKED"

        # --------------------------------
        # PHASE 5
        # GEOFENCE EXIT
        # --------------------------------

        else:

            lat += 0.002
            lon += 0.002

            status = "MOVING"

        is_safe = inside_geofence(
            lat,
            lon,
            SAFE_LATITUDE,
            SAFE_LONGITUDE,
            GEOFENCE_RADIUS
        )

        if not is_safe:

            status = "THEFT DETECTED"

        alert = generate_alert(
            status
        )

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        print(
            f"{timestamp} | "
            f"{lat:.6f} | "
            f"{lon:.6f} | "
            f"{status} | "
            f"{alert}"
        )

        save_record(
            timestamp,
            lat,
            lon,
            status,
            alert
        )

        time.sleep(1)

    print(
        "\nSimulation Complete"
    )

    print(
        f"CSV Saved -> {CSV_FILE}"
    )


if __name__ == "__main__":

    simulate_vehicle()