from xmlrpc.server import SimpleXMLRPCServer
import base64

counter = 0

def increment(token):
    if token != "valid_token":
        return {"error": "Invalid token"}

    global counter
    counter += 1
    return {"result": counter}

def upload(token, file_data):
    if token != "valid_token":
        return {"error": "Invalid token"}

    data = base64.b64decode(file_data)

    with open("xml.jpg", "wb") as f:
        f.write(data)

    return {"size": len(data)}

server = SimpleXMLRPCServer(("localhost", 8000))
server.register_function(increment)
server.register_function(upload)

server.serve_forever()