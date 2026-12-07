from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Ajifola — Automatically Deployed!",
        "description": "My first deployed Python application",
        "version": "1.0.0"
    })

@app.route("/health")
def health():
    return jsonify({
        "application": "Ajifola Web App",
        "status": "healthy"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)