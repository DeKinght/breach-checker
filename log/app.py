from datetime import datetime, timezone

from flask import Flask, Response, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

app = Flask(__name__)

# Licznik prób; jedyna etykieta to wynik (true/false) - bez skrótu
LOG_ATTEMPTS = Counter("log_attempts", "Liczba zarejestrowanych prób sprawdzenia", ["found"])


@app.post("/log")
def log_attempt():
    data = request.get_json(silent=True) or {}
    # Tylko metadane próby - usługa log nie dostaje pełnego skrótu, hasła ani adresu IP
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hash_prefix": str(data.get("hash_prefix", ""))[:5],
        "found": bool(data.get("found")),
    }
    print(f"log: {entry}", flush=True)
    LOG_ATTEMPTS.labels(found="true" if entry["found"] else "false").inc()
    return jsonify({"status": "logged"}), 201


@app.get("/metrics")
def metrics():
    # Format tekstowy, który odczytuje Prometheus
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)


@app.get("/health")
def health():
    return jsonify({"status": "ok"})