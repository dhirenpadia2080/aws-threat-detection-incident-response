import json


def detect_threats(events):
    alerts = []

    for event in events:
        event_name = event.get("eventName", "")
        username = event.get("userName", "Unknown")
        source_ip = event.get("sourceIPAddress", "Unknown")
        event_time = event.get("eventTime", "Unknown")

        severity = None
        description = None
        recommendation = None

        if event_name == "ConsoleLogin" and event.get("errorMessage"):
            severity = "MEDIUM"
            description = "Failed AWS console login attempt"
            recommendation = "Review authentication activity."

        elif event_name == "StopLogging":
            severity = "HIGH"
            description = "CloudTrail logging was stopped"
            recommendation = "Investigate immediately and restore logging if necessary."

        elif event_name == "CreateAccessKey":
            severity = "MEDIUM"
            description = "A new IAM access key was created"
            recommendation = "Verify whether the access key creation was authorized."

        if severity:
            alerts.append({
                "event": event_name,
                "username": username,
                "source_ip": source_ip,
                "event_time": event_time,
                "severity": severity,
                "description": description,
                "recommendation": recommendation
            })

    return alerts
