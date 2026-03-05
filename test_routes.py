import os
import sys
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
import django
django.setup()

from django.test import Client

c = Client()
resp = c.get('/api/v1/')
print('STATUS:', resp.status_code)
try:
    print('RESPONSE:', json.dumps(resp.json(), indent=2))
except Exception:
    print('RESPONSE RAW:', resp.content)
