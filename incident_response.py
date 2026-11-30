
def respond_to_incidents(alerts):
    incidents = []

    for alert in alerts:
        severity = alert.get("severity", "LOW")

        if severity == "HIGH":
            priority = "CRITICAL"
            action = (
                "Investigate immediately, verify the activity, "
                "and restore CloudTrail logging if it was stopped."
            )

        elif severity == "MEDIUM":
            priority = "MODERATE"
            action = (
                "Review the activity, verify the user's identity, "
                "and confirm whether the action was authorized."
            )

        else:
            priority = "LOW"
            action = "Monitor the activity and review if necessary."

        incident = {
            "event": alert.get("event"),
            "username": alert.get("username"),
            "source_ip": alert.get("source_ip"),
            "severity": severity,
            "priority": priority,
            "description": alert.get("description"),
            "response_action": action,
            "status": "OPEN"
        }

        incidents.append(incident)

    return incidents
