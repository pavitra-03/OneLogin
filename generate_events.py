import os
import sys
import time
import requests

SUBDOMAIN = os.environ.get("ONELOGIN_SUBDOMAIN", "").strip()
CLIENT_ID = os.environ.get("ONELOGIN_CLIENT_ID", "").strip()
CLIENT_SECRET = os.environ.get("ONELOGIN_CLIENT_SECRET", "").strip()
EVENTS_PER_RUN = int(os.environ.get("EVENTS_PER_RUN", "5"))
DELAY_SECONDS = int(os.environ.get("DELAY_SECONDS", "15"))

if not all([SUBDOMAIN, CLIENT_ID, CLIENT_SECRET]):
    print("Error: Missing OneLogin secrets.")
    sys.exit(1)

TOKEN_URL = f"https://{SUBDOMAIN}.onelogin.com/auth/oauth2/v2/token"
REVOKE_URL = f"https://{SUBDOMAIN}.onelogin.com/auth/oauth2/revoke"

for i in range(1, EVENTS_PER_RUN + 1):
    try:
        response = requests.post(
            TOKEN_URL,
            auth=(CLIENT_ID, CLIENT_SECRET),
            json={"grant_type": "client_credentials"},
            timeout=15,
        )
        if response.status_code == 200:
            token = response.json().get("access_token")
            print(f"[{i}/{EVENTS_PER_RUN}] Success: OAuth token issued.")
            if token:
                requests.post(
                    REVOKE_URL,
                    auth=(CLIENT_ID, CLIENT_SECRET),
                    json={"access_token": token},
                    timeout=15,
                )
                print(f"[{i}/{EVENTS_PER_RUN}] Token revoked.")
        else:
            print(f"[{i}/{EVENTS_PER_RUN}] Failed ({response.status_code}): {response.text}")
    except requests.RequestException as e:
        print(f"[{i}/{EVENTS_PER_RUN}] Request error: {e}")

    if i < EVENTS_PER_RUN:
        time.sleep(DELAY_SECONDS)
