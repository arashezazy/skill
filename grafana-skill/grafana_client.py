import requests

class GrafanaClient:
    def __init__(self, url, token):
        self.url = url
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

    def list_dashboards(self):
        r = requests.get(
            f"{self.url}/api/search",
            headers=self.headers
        )
        r.raise_for_status()
        return r.json()

    def get_dashboard(self, uid):
        r = requests.get(
            f"{self.url}/api/dashboards/uid/{uid}",
            headers=self.headers
        )
        r.raise_for_status()
        return r.json()
