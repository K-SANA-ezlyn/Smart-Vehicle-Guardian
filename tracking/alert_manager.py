def generate_alert(status):

    if status == "THEFT DETECTED":
        return "THEFT ALERT"

    elif status == "GEOFENCE BREACH":
        return "GEOFENCE ALERT"

    return "NONE"