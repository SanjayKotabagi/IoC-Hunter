import requests
from flask import current_app

class ThreatFeedService:
    def __init__(self):
        self.abuseipdb_key = current_app.config.get('ABUSEIPDB_API_KEY')
        self.alienvault_key = current_app.config.get('ALIENVAULT_API_KEY')

    def fetch_latest_iocs(self):
        """
        Fetches IoCs from various sources and returns a unified list.
        """
        iocs = []
        iocs.extend(self._mock_fetch_abuseipdb())
        # In a real scenario, you'd implement actual API calls here
        return iocs

    def _mock_fetch_abuseipdb(self):
        """
        Mock implementation for fetching recent malicious IPs.
        """
        return [
            {"value": "185.15.247.140", "type": "IP", "risk_score": 85, "source": "AbuseIPDB"},
            {"value": "malicious-domain-example.com", "type": "Domain", "risk_score": 90, "source": "AlienVault OTX"},
            {"value": "44d88612fea8a8f36de82e1278abb02f", "type": "Hash", "risk_score": 100, "source": "AlienVault OTX"}
        ]
