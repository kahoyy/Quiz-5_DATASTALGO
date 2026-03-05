# Quiz 5 — Backend

Quick instructions to run the Django API locally.

## Prerequisites
- Python 3.10+ installed
- Git (optional)

## Setup (Windows)
1. Create and activate a virtual environment
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1  # PowerShell
```

If PowerShell blocks script execution, run this once in an elevated or admin PowerShell:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Or use Command Prompt (CMD):
```powershell
.venv\Scripts\activate.bat
```
On some Windows setups you may need `py -3` instead of `python`.
2. Install dependencies
```powershell
pip install -r requirements.txt
```
If a `requirements.txt` is not present, install the main deps:
```powershell
pip install django djangorestframework djangorestframework-simplejwt
```
To create a `requirements.txt` after installing packages locally run:
```powershell
pip freeze > requirements.txt
```
3. Apply database migrations
```powershell
python backend/manage.py makemigrations
python backend/manage.py migrate
```
4. (Optional) Create a superuser
```powershell
python backend/manage.py createsuperuser
```

## Run development server
```powershell
python backend/manage.py runserver
```
Open http://127.0.0.1:8000/api/v1/ to see the routes.

## Available API endpoints
- POST /api/v1/conversation/ — create conversation (`chat_view`)
- GET  /api/v1/conversations/ — list conversations (`conversation_list_view`)
- GET  /api/v1/conversations/<id>/ — conversation detail (`conversation_detail_view`)
- POST /api/v1/auth/signup/ — register (returns JWT tokens)
- POST /api/v1/auth/signin/ — obtain JWT tokens
- GET  /api/v1/products/ — sample products list

## Quick automated tests
You can run the small test scripts included in the repo to sanity-check the API (they use Django's test client):
```powershell
python test_signup.py
python test_conversation.py
python test_routes.py
```
Or use Django's test runner (recommended):
```powershell
python backend/manage.py test
```

## Notes & Troubleshooting
- If you see a `DisallowedHost` error while running test scripts, add `testserver` to `ALLOWED_HOSTS` in `backend/backend/settings.py`.
- If you change Python packages, run `pip freeze > requirements.txt` to update the lock file.
- To stop the dev server running in a terminal: press `Ctrl+C` in that terminal.

## Key files
- backend/backend/settings.py — project settings
- backend/base/views.py — API root and helper views
- backend/conversations/ — conversation models, serializers, views, urls
- backend/authentication/ — auth serializers, views, urls

