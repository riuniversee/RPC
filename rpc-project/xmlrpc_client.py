import xmlrpc.client
import base64

proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")
token = "valid_token"

print("Counter:", proxy.increment(token))

with open("test.jpg", "rb") as f:
    encoded = base64.b64encode(f.read()).decode()

print("Upload:", proxy.upload(token, encoded))