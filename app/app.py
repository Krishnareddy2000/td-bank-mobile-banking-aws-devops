"""Mobile banking web app (demo) - Flask service for ECS behind an ALB."""
import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok", service="mobile-banking")

@app.get("/")
def index():
    return jsonify(service="mobile-banking", version=os.getenv("APP_VERSION", "1.0.0"))

@app.get("/api/accounts")
def accounts():
    # Demo data only - in production this reads from Amazon RDS (PostgreSQL)
    return jsonify(accounts=[{"id": "demo-001", "type": "checking", "balance": 1250.00}])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
