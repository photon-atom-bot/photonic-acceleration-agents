"""Small HTTP adapter for a configured Mesh inference endpoint."""
import os
import requests

def sendinferenceto_mesh(value, endpoint=None):
    url = endpoint or os.environ.get("MESH_INFERENCE_URL", "http://localhost:8000/api/inference")
    response = requests.post(url, json={"signal": value}, timeout=15)
    response.raise_for_status()
    return response.json()

def copilotagenthandler(event):
    input_value = event.get("input", 1.0)
    return {"mesh_output": sendinferenceto_mesh(input_value)}
