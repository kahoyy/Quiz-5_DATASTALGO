import os
import sys
import json
import pathlib

# Ensure the project's "backend" package is on sys.path so Django can import settings
BASE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
import django
django.setup()

from django.test import Client

c = Client()

payload = {'username': 'apitestuser', 'email': 'apitest@example.com', 'password': 'TestPass123'}
resp = c.post('/api/v1/auth/signup/', data=json.dumps(payload), content_type='application/json')
print('STATUS:', resp.status_code)
try:
    print('RESPONSE:', json.dumps(resp.json(), indent=2))
except Exception:
    print('RESPONSE RAW:', resp.content)
