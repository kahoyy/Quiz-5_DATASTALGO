import os
import sys
import json
import pathlib

# Ensure Django settings import works
BASE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
import django
django.setup()

from django.test import Client

c = Client()

# Signup
signup_payload = {'username': 'convuser', 'email': 'conv@example.com', 'password': 'ConvPass123'}
resp = c.post('/api/v1/auth/signup/', data=json.dumps(signup_payload), content_type='application/json')
print('SIGNUP STATUS:', resp.status_code)
print('SIGNUP RESP:', resp.json())

access = resp.json().get('tokens', {}).get('access')
if not access:
    print('No access token obtained; aborting.')
    sys.exit(1)

auth_header = {'HTTP_AUTHORIZATION': f'Bearer {access}'}

# Create conversation
create_payload = {'title': 'Test Conversation', 'role': 'user', 'content': 'Hello from test'}
resp = c.post('/api/v1/conversation/', data=json.dumps(create_payload), content_type='application/json', **auth_header)
print('CREATE STATUS:', resp.status_code)
print('CREATE RESP:', json.dumps(resp.json(), indent=2))

# List conversations
resp = c.get('/api/v1/conversations/', **auth_header)
print('LIST STATUS:', resp.status_code)
print('LIST RESP:', json.dumps(resp.json(), indent=2))

# Detail view
convs = resp.json()
if convs:
    conv_id = convs[0].get('id')
    resp = c.get(f'/api/v1/conversations/{conv_id}/', **auth_header)
    print('DETAIL STATUS:', resp.status_code)
    print('DETAIL RESP:', json.dumps(resp.json(), indent=2))
else:
    print('No conversations found.')
