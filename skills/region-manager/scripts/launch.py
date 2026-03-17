import os
import json
import requests
import logging
from typing import Dict, Any

logger = logging.getLogger("region_manager")

TEMBOAI_API_URL = os.getenv("TEMBOAI_API_URL", "https://api.temboai.com/v1")
TEMBOAI_TOKEN   = os.getenv("TEMBOAI_TOKEN")   # Bearer token

def launch_region(
    region: str,
    image: str = "openclaw/health-worker:latest",
    cpu: str = "500m",
    memory: str = "512Mi",
    env: Dict[str, str] | None = None,
) -> Dict[str, Any]:
    """
    Calls TemboAI to start a container in the given region.
    Returns a dict with:
        - region
        - endpoint (e.g., "http://<ip>:<port>")
        - container_id
    """
    if not TEMBOAI_TOKEN:
        raise RuntimeError("TEMBOAI_TOKEN not set")

    payload = {
        "region": region,
        "image": image,
        "resources": {"cpu": cpu, "memory": memory},
        "env": env or {},
    }
    headers = {"Authorization": f"Bearer {TEMBOAI_TOKEN}", "Content-Type": "application/json"}
    resp = requests.post(f"{TEMBOAI_API_URL}/workers", json=payload, headers=headers, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    logger.info(f"Launched worker in {region}: {data}")
    return {
        "region": region,
        "endpoint": data.get("endpoint"),
        "container_id": data.get("id"),
        "raw": data,
    }

__all__ = ["launch_region"]