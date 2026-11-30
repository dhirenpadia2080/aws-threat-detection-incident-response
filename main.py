import json

from detector import detect_threats
from incident_response import respond_to_incidents
from reporting import save_report


def main():
    with open("test_events.json", "r") as file:
        events = json.load(file)

    print("=" * 60)
    print("       AWS THREAT DETECTION AND INCIDENT RESPONSE")
    print("=" * 60)

    print("\n[INFO] Analysing security events...")

    alerts = detect_threats(events)

    print(f"[INFO] Events analysed: {len(events)}")
    print(f"[INFO] Threats detected: {len(alerts)}")

    print("\n[INFO] Generating incident response plans...")

    incidents = respond_to_incidents(alerts)

    print(f"[INFO] Incidents generated: {len(incidents)}")

    for incident in incidents:
        print("\n" + "-" * 50)
        print(f"Event: {incident['event']}")
        print(f"Severity: {incident['severity']}")
        print(f"Priority: {incident['priority']}")
        print(f"Status: {incident['status']}")
        print(f"Response: {incident['response_action']}")

    save_report(alerts, incidents)

    print("\n" + "=" * 60)
    print("       SECURITY ANALYSIS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
