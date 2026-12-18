import subprocess, os, re, shutil, requests
from fastapi import APIRouter
from pydantic import BaseModel
import phonenumbers
from phonenumbers import geocoder, carrier

router = APIRouter()

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY", "").strip()
RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST", "mobileinfo.p.rapidapi.com")
RAPIDAPI_URL = f"https://{RAPIDAPI_HOST}/v1/mobile/track"


class CheckRequest(BaseModel):
    value: str


@router.post("/mobile")
def check_mobile(payload: CheckRequest):
    value = payload.value.strip()
    # Normalize for breach search and circle lookup
    normalized = re.sub(r"\D", "", value)

    # Breach search via local script
    script_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "data", "BreachCompilation", "query.sh")
    )
    bash_path = shutil.which("bash") or r"C:\Program Files\Git\bin\bash.exe"
    breaches = []
    breach_error = None
    breach_unavailable = None

    if not os.path.isfile(script_path):
        breach_unavailable = "Mobile breach lookup is unavailable in this public demo because the local BreachCompilation dataset is excluded for privacy and security."
    else:
        try:
            result = subprocess.run(
                [bash_path, script_path, normalized],
                capture_output=True, text=True, check=True
            )
            output = result.stdout or ""
            for line in output.strip().splitlines():
                parts = line.split(":", 1)
                breaches.append({
                    "mobile": parts[0],
                    "leaked_info": parts[1] if len(parts) > 1 else "breached"
                })
        except subprocess.CalledProcessError as e:
            breach_error = f"Query failed: {e.stderr.strip() or e}"
        except Exception as e:
            breach_error = str(e)

    # Country + carrier via libphonenumber
    location_info = {}
    try:
        cleaned_value = re.sub(r"[^\d+]", "", value)
        number = phonenumbers.parse(cleaned_value, None) if cleaned_value.startswith("+") \
            else phonenumbers.parse(cleaned_value, "IN")
        country = geocoder.description_for_number(number, "en")
        provider = carrier.name_for_number(number, "en")
        location_info = {"country": country or "Unknown", "carrier": provider or "Unknown"}
    except Exception as e:
        location_info = {"error": str(e)}

    # Circle via RapidAPI Mobile Info
    circle_info = {}
    rapidapi_key = os.getenv("RAPIDAPI_KEY", RAPIDAPI_KEY).strip()
    if not rapidapi_key:
        circle_info = {
            "unavailable": "Indian telecom circle lookup is unavailable in this public demo (RapidAPI key not configured)."
        }
    else:
        try:
            api_payload = {"mobile": normalized[-10:]}  # Indian numbers: last 10 digits
            headers = {
                "x-rapidapi-key": rapidapi_key,
                "x-rapidapi-host": RAPIDAPI_HOST,
                "Content-Type": "application/json"
            }
            resp = requests.post(RAPIDAPI_URL, json=api_payload, headers=headers, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                circle_info = {
                    "operator": data.get("operator", "Unknown"),
                    "circle": data.get("circle", "Unknown"),
                    "series": data.get("series", "Unknown")
                }
            else:
                circle_info = {"error": f"API returned {resp.status_code}"}
        except Exception as e:
            circle_info = {"error": str(e)}

    return {
        "breaches": breaches,
        "unavailable": breach_unavailable,
        "location": location_info,
        "circle": circle_info,
        "error": breach_error
    }