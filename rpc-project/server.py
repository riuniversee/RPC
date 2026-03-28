from flask import Flask, request, jsonify, render_template
from storage import increment
from auth import verify_token, generate_token
import base64

app = Flask(__name__)

# GUI
@app.route("/")
def home():
    return render_template("index.html")

# RPC ENDPOINT
@app.route("/rpc", methods=["POST"])
def rpc():
    data = request.json

    token = data.get("token")
    if not token or not verify_token(token):
        return jsonify({"error": "Invalid token"}), 401

    method = data.get("method")
    params = data.get("params", {})

    if method == "increment":
        return jsonify({"result": increment()})

    elif method == "upload":
        try:
            file_data = base64.b64decode(params["file"])
            filename = params.get("filename", "hasil.jpg")

            with open(filename, "wb") as f:
                f.write(file_data)

            return jsonify({
                "filename": filename,
                "size": len(file_data)
            })
        except:
            return jsonify({"error": "Invalid file"}), 422

    return jsonify({"error": "Method not found"}), 400

# GUI ENDPOINTS
@app.route("/increment")
def gui_increment():
    return {"result": increment()}

@app.route("/upload", methods=["POST"])
def gui_upload():
    data = request.json

    try:
        file_data = base64.b64decode(data["file"])

        with open("gui_upload.jpg", "wb") as f:
            f.write(file_data)

        return {
            "filename": "gui_upload.jpg",
            "size": len(file_data)
        }
    except:
        return {"error": "Upload failed"}

if __name__ == "__main__":
    app.run(debug=True)