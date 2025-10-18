from flask import Flask, jsonify, make_response
from datetime import datetime, timezone
import requests
import os

app = Flask(__name__)

USER_EMAIL = os.getenv('USER_EMAIL', 'nmurigi@kabarak.ac.ke')
USER_NAME = os.getenv('USER_NAME', 'Stanley Murigi Njoroge')
USER_STACK = os.getenv('USER_STACK', 'Python/Flask/Django')


def current_utc_iso():
    now = datetime.now(timezone.utc)
    iso = now.isoformat(timespec='milliseconds')
    if iso.endswith('+00:00'):
        iso = iso.replace('+00:00', 'Z')
    return iso

def fetch_cat_fact():
    try:
        response = requests.get("https://catfact.ninja/fact", timeout=3)
        response.raise_for_status()
        return response.json().get("fact", "No cat fact available at the moment.")
    except Exception:
        return "No cat fact available at the moment."

@app.route('/me', methods=['GET'])
def me():
    fact = fetch_cat_fact()

    payload = {
    "status": "success",
    "user": {
        "email": USER_EMAIL,
        "name": USER_NAME,
        "stack": USER_STACK,
    },
    "timestamp": current_utc_iso(),
    "fact": fact,
}

    response = make_response(jsonify(payload), 200)
    response.headers['Content-Type'] = 'application/json'
    return response

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

