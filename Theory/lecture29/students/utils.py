import logging
import requests
logger = logging.getLogger(__name__)

def get_external_data(item_id):
    """Fetch external data safely; return a predictable structure on timeout."""
    try:
        response = requests.get(f"https://example.com/api/items/{item_id}", timeout=5)
        response.raise_for_status()
        return {"data": response.json(), "error": None}
    except requests.Timeout:
        logger.warning("External service timed out for item_id=%s", item_id)
        return {"data": None, "error": "External service timed out"}
    except requests.RequestException as exc:
        logger.error("External service request failed: %s", exc)
        return {"data": None, "error": "External service unavailable"}
