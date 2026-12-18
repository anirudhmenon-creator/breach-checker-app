import hashlib
import requests
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class CheckRequest(BaseModel):
    value: str


@router.post("/password")
def check_password(payload: CheckRequest):
    """
    Checks password against HIBP Pwned Passwords using k-Anonymity.
    Sends first 5 hash characters to HIBP, counts matches.
    Passwords are never logged or stored.
    """
    try:
        sha1 = hashlib.sha1(payload.value.encode("utf-8")).hexdigest().upper()
        prefix, suffix = sha1[:5], sha1[5:]
        url = f"https://api.pwnedpasswords.com/range/{prefix}"
        resp = requests.get(url, timeout=10)
        if resp.status_code != 200:
            return {"leaked": False, "times_seen": 0, "error": f"API {resp.status_code}"}

        times_seen = 0
        for line in resp.text.splitlines():
            line_suffix, count = line.split(":")
            if line_suffix == suffix:
                times_seen = int(count)
                break

        return {"leaked": times_seen > 0, "times_seen": times_seen}
    except requests.RequestException:
        return {"leaked": False, "times_seen": 0, "error": "Unable to reach HIBP Pwned Passwords service."}
    except Exception:
        return {"leaked": False, "times_seen": 0, "error": "Password check failed."}