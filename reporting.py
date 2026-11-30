import json
from datetime import datetime, timezone


def save_report(alerts, incidents):
    report = {
        "project": "AWS Threat Detection and Incident Response",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_alerts": len(alerts),
        "total_incidents": len(incidents),
        "alerts": alerts,
        "incidents": incidents
    }

    with open("incident_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\n[INFO] JSON incident report saved: incident_report.json")
