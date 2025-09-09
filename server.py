from flask import Flask, request, jsonify
import requests
import time

app = Flask(__name__)

# Change this to your ESP32's local IP
ESP32_URL = "http://192.168.1.32/webhook"

@app.route("/webhook", methods=["POST"])
def webhook():
    try:
        # Get JSON or raw body from Make.com
        if request.is_json:
            data = request.get_json()
        else:
            data = request.data.decode("utf-8")

        # Forward data to ESP32
        resp = requests.post(ESP32_URL, data=data, headers={"Content-Type": "application/json"})

        return jsonify({"status": "forwarded", "esp32_response": resp.text}), resp.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/", methods=["GET"])
def health():
    return "ESP32 Proxy Server Running", 200
