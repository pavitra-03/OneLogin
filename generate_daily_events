import os
import sys
import time
import requests

SUBDOMAIN = os.environ.get("ONELOGIN_SUBDOMAIN", "").strip()
CLIENT_ID = os.environ.get("ONELOGIN_CLIENT_ID", "").strip()
CLIENT_SECRET = os.environ.get("ONELOGIN_CLIENT_SECRET", "").strip()
EVENTS_PER_RUN = int(os.environ.get("EVENTS_PER_RUN", "5"))
DELAY_SECONDS = int(os.environ.get("DELAY_SECONDS", "5"))

if not all([SUBDOMAIN, CLIENT_ID, CLIENT_SECRET]):
    print("Error: Missing ONELOGIN_SUBDOMAIN, ONELOGIN_CLIENT_ID, or ONELOGIN_CLIENT_SECRET.")
    sys.exit(1)

TOKEN_URL = f"https://{SUBDOMAIN}.onelogin.com/auth/oauth2/v2/token"

for i in range(1, EVENTS_PER_RUN + 1):
    try:
        response = requests.post(
            TOKEN_URL,
            auth=(CLIENT_ID, CLIENT_SECRET),
            json={"grant_type": "client_credentials"},
            timeout=15,
        )
        if response.status_code == 200:
            print(f"[{i}/{EVENTS_PER_RUN}] Success: OAuth token event generated.")
        else:
            print(f"[{i}/{EVENTS_PER_RUN}] Failed ({response.status_code}): {response.text}")
    except requests.RequestException as e:
        print(f"[{i}/{EVENTS_PER_RUN}] Request error: {e}")

    if i < EVENTS_PER_RUN:
        time.sleep(DELAY_SECONDS)
