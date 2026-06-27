from grafana_client import GrafanaClient
import os

grafana = GrafanaClient(
    url=os.getenv("GRAFANA_URL"),
    token=os.getenv("GRAFANA_TOKEN")
)

def list_dashboards():
    return grafana.list_dashboards()

def get_dashboard(uid: str):
    return grafana.get_dashboard(uid)
