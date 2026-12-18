# Breach Checker

A full-stack security utility built with **FastAPI** and **React (Vite)** for checking passwords, usernames, mobile numbers, and (optionally, with a local dataset) email/mobile breach records from a single web interface.

## Features

- **Password Breach Check (`/check/password`)**: Uses the Have I Been Pwned (HIBP) Pwned Passwords API with **k-Anonymity** — only the first 5 characters of the SHA-1 hash are sent externally, so plaintext passwords never leave the backend.
- **Username OSINT Check (`/check/username`)**: Checks profile availability across GitHub, X (Twitter), Reddit, Instagram, and LinkedIn via HTTP status heuristics.
- **Mobile Info & Lookup (`/check/mobile`)**:
  - Parses country and carrier information offline using `phonenumbers`.
  - Queries telecom operator, circle, and series information for Indian mobile numbers via RapidAPI (`mobileinfo.p.rapidapi.com`) when `RAPIDAPI_KEY` is configured.
  - Supports optional local breach lookup when a local `BreachCompilation` dataset is configured.
- **Email Breach Lookup (`/check/email`)**: Queries an optional local `BreachCompilation/query.sh` dataset (not included in this repository).

## Tech Stack

- **Backend**: Python, FastAPI, Uvicorn, Requests, `phonenumbers`
- **Frontend**: React 19, Vite 7

## Project Structure

```text
breach-checker-app/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── routes/
│   │       ├── email.py
│   │       ├── mobile.py
│   │       ├── password.py
│   │       └── username.py
│   ├── .env.example
│   └── requirements.txt
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/ResultForm.jsx
│   │   └── hacker.css
│   ├── .env.example
│   └── package.json
├── installer/           # Windows setup helper scripts
├── start.bat            # Windows launcher script
└── LICENSE
```

## Local Setup

### Prerequisites

- **Python 3.10+**
- **Node.js 18+ and npm**
- *(Optional, for local email/mobile dataset queries)* **Git Bash** (Windows) or `bash` (Linux/macOS)

### 1. Backend Setup

```bash
cd backend
python -m venv venv

# Windows (Command Prompt)
venv\Scripts\activate.bat

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

Set your optional RapidAPI key in the environment before starting the backend (see `backend/.env.example`):

```bash
# Windows (PowerShell)
$env:RAPIDAPI_KEY="your_rapidapi_key_here"

# Linux / macOS
export RAPIDAPI_KEY="your_rapidapi_key_here"
```

Start the API server:

```bash
uvicorn app.main:app --reload
```

The backend runs at `http://localhost:8000` (health check at `GET /`).

### 2. Frontend Setup

In a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend runs at `http://localhost:5173`. To point the frontend at a different backend URL, set `VITE_API_BASE` (see `frontend/.env.example`).

### Windows Helper Scripts

On Windows, you can also use the helper batch scripts in `installer/` (`check_prereqs.bat`, `install_backend.bat`, `install_frontend.bat`) and launch both servers with `start.bat`.

## Functionality & Limitations

- **No Sensitive Breach Dataset Included**: The `BreachCompilation` dataset is intentionally excluded from this repository for security, privacy, and legal reasons. Without a local dataset placed at `backend/app/data/BreachCompilation/query.sh` (ignored by Git), `/check/email` and the local breach portion of `/check/mobile` return a clean notice that the local dataset is not configured.
- **RapidAPI Key Required for Mobile Circle Lookup**: Indian telecom circle/operator lookup requires setting the `RAPIDAPI_KEY` environment variable for `mobileinfo.p.rapidapi.com`. Without it, `phonenumbers` country and carrier lookup still functions normally.
- **Username OSINT Heuristics**: Profile checks rely on direct HTTP `GET` status codes; some platforms (such as Instagram, LinkedIn, or X) may rate-limit or return non-200/404 status codes depending on network/bot-protection rules.
- **CORS & Privacy**: `backend/app/main.py` restricts CORS via the `ALLOWED_ORIGINS` environment variable (defaulting to `http://localhost:5173,http://127.0.0.1:5173`). All `/check/*` endpoints use `POST` JSON bodies and avoid logging or storing user inputs.

## Attribution & License

- Original project and contributions by **MIDHUN M** ([Midhun-M-git/breach-checker-app](https://github.com/Midhun-M-git/breach-checker-app)).
- Licensed under the **MIT License** — see [LICENSE](LICENSE) for full copyright and license terms.
