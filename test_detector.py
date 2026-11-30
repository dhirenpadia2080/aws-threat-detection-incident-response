import unittest

from detector import detect_threats


class TestThreatDetection(unittest.TestCase):

    def test_failed_console_login(self):
        events = [{
            "eventName": "ConsoleLogin",
            "userName": "test-user",
            "sourceIPAddress": "198.51.100.25",
            "errorMessage": "Failed authentication"
        }]

        alerts = detect_threats(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["severity"], "MEDIUM")

    def test_cloudtrail_stopped(self):
        events = [{
            "eventName": "StopLogging",
            "userName": "test-user"
        }]

        alerts = detect_threats(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["severity"], "HIGH")

    def test_access_key_created(self):
        events = [{
            "eventName": "CreateAccessKey",
            "userName": "test-user"
        }]

        alerts = detect_threats(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["severity"], "MEDIUM")

    def test_normal_event(self):
        events = [{
            "eventName": "DescribeInstances",
            "userName": "test-user"
        }]

        alerts = detect_threats(events)

        self.assertEqual(len(alerts), 0)


if __name__ == "__main__":
    unittest.main()
