import requests
from fastapi import APIRouter, Query

router = APIRouter()

SITES = {
    "GitHub": "https://github.com/{user}",
    "Twitter": "https://x.com/{user}",
    "Reddit": "https://www.reddit.com/user/{user}",
    "Instagram": "https://www.instagram.com/{user}",
    "LinkedIn": "https://www.linkedin.com/in/{user}",
}

@router.get("/username")
def check_username(value: str = Query(...)):
    """
    Lightweight OSINT presence check via HTTP HEAD/GET status.
    """
    results = {}
    for site, url_template in SITES.items():
        url = url_template.format(user=value)
        status = "unknown"
        profile = None
        try:
            resp = requests.get(url, timeout=8)
            # Heuristic: 200 generally means profile exists; 404 not found; others unknown
            if resp.status_code == 200:
                status = "found"
                profile = url
            elif resp.status_code == 404:
                status = "not_found"
            else:
                status = f"status_{resp.status_code}"
        except Exception:
            status = "error"
        results[site] = {"status": status, "profile": profile}
    return {"username": value, "results": results}