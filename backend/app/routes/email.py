import os
import shutil
import subprocess
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class CheckRequest(BaseModel):
    value: str


@router.post("/email")
def check_email(payload: CheckRequest):
    """
    Queries local BreachCompilation via query.sh for email breaches.
    Expected output lines: "email:leaked_info"
    Inputs are never logged or stored.
    """
    value = payload.value.strip()

    # Correct path from app/routes/email.py to query.sh
    script_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "data", "BreachCompilation", "query.sh")
    )

    # Resolve bash cross-platform (fallback to Git Bash on Windows)
    bash_path = shutil.which("bash") or r"C:\Program Files\Git\bin\bash.exe"

    breaches = []
    error = None

    if not os.path.isfile(script_path):
        return {
            "breaches": breaches,
            "unavailable": "Email breach lookup is unavailable in this public demo because the local BreachCompilation dataset is excluded for privacy and security.",
            "error": None
        }

    try:
        result = subprocess.run(
            [bash_path, script_path, value],
            capture_output=True, text=True, check=True
        )
        output = result.stdout or ""
        for line in output.strip().splitlines():
            parts = line.split(":", 1)
            breaches.append({
                "email": parts[0],
                "password": parts[1] if len(parts) > 1 else "breached"
            })
    except subprocess.CalledProcessError as e:
        error = f"Query failed: {e.stderr.strip()}"
    except Exception as e:
        error = str(e)

    return {
        "breaches": breaches,
        "unavailable": None,
        "error": error
    }