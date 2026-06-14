from tracking.analytics import distance_km


def estimate_speed(df):

    if len(df) < 2:
        return 0

    total_distance = 0

    for i in range(1, len(df)):

        total_distance += distance_km(
            df.iloc[i - 1]["latitude"],
            df.iloc[i - 1]["longitude"],
            df.iloc[i]["latitude"],
            df.iloc[i]["longitude"]
        )

    total_seconds = len(df)

    total_hours = total_seconds / 3600

    if total_hours <= 0:
        return 0

    speed = total_distance / total_hours

    if speed > 120:
        speed = 120

    return round(speed, 2)


def get_start_location(df):

    return (
        round(float(df.iloc[0]["latitude"]), 5),
        round(float(df.iloc[0]["longitude"]), 5)
    )


def get_end_location(df):

    return (
        round(float(df.iloc[-1]["latitude"]), 5),
        round(float(df.iloc[-1]["longitude"]), 5)
    )


def vehicle_health(status):

    if status == "THEFT DETECTED":
        return "CRITICAL"

    elif status == "MOVING":
        return "GOOD"

    elif status == "SAFE":
        return "EXCELLENT"

    else:
        return "UNKNOWN"