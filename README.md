# AWS Threat Detection and Incident Response

## Project Overview

Developed a Python-based AWS threat detection and incident response system that analyzes simulated AWS security events, identifies suspicious activity, classifies alerts by severity, and generates incident response recommendations.

The project demonstrates fundamental cloud security monitoring, threat detection, incident handling, and automated reporting concepts.

## Key Features

- Detects failed AWS Console login attempts.
- Identifies CloudTrail logging interruption events.
- Detects IAM access key creation events.
- Classifies alerts using severity levels.
- Generates incident response recommendations.
- Assigns incident priorities and tracks incident status.
- Generates structured JSON incident reports.
- Includes automated unit tests using Python unittest.

## Technologies Used

- Python 3
- AWS security event concepts
- JSON
- Python unittest
- Git and GitHub

## Project Structure

```text
aws-threat-detection-incident-response/
├── detector.py
├── incident_response.py
├── reporting.py
├── main.py
├── test_detector.py
├── test_events.json
├── incident_report.json
└── .gitignore
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/aws-threat-detection-incident-response.git
```

Navigate into the project:

```bash
cd aws-threat-detection-incident-response
```

Run the application:

```bash
python main.py
```

Run automated tests:

```bash
python -m unittest test_detector -v
```

## Testing Results

- Simulated events analysed: 3
- Threats detected: 3
- Incident records generated: 3
- Automated unit tests passed: 4

## Security Detection Scenarios

| Event | Severity | Priority |
|---|---|---|
| Failed Console Login | MEDIUM | MODERATE |
| CloudTrail StopLogging | HIGH | CRITICAL |
| IAM CreateAccessKey | MEDIUM | MODERATE |

## Project Limitations

- Uses simulated security events for testing.
- Does not currently connect to live AWS GuardDuty findings.
- Does not automatically execute incident remediation.
- Detection coverage is limited to the implemented event patterns.

## Learning Outcomes

- Python-based security event analysis.
- AWS CloudTrail security event concepts.
- Threat severity classification.
- Incident response workflow design.
- JSON reporting and automated testing.

## Author

Dhiren Padia

GitHub: https://github.com/dhirenpadia2080

*This project was developed for educational and cloud security portfolio purposes.*
