import requests
import base64
from auth import generate_token

URL = "http://127.0.0.1:5000/rpc"

token = generate_token()

# Counter
res = requests.post(URL, json={
    "method": "increment",
    "params": {},
    "token": token
})
print("Counter:", res.json())

# Upload
with open("test.jpg", "rb") as f:
    encoded = base64.b64encode(f.read()).decode()

res = requests.post(URL, json={
    "method": "upload",
    "params": {
        "file": encoded,
        "filename": "hasil.jpg"
    },
    "token": token
})
print("Upload:", res.json())