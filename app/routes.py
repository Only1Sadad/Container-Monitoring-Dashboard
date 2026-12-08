"""
This module defines the API endpoints for the Container Monitoring Dashboard application.

"""

from flask import Blueprint, jsonify, render_template, Response # type: ignore
from app.redis_client import redis_client
from app.docker_monitor import get_container_info
import json
from datetime import datetime, timezone


main = Blueprint('main', __name__)



def save_container_metrics(containers):
    """Save container monitoring data in Redis."""

    timestamp = datetime.now(timezone.utc).isoformat()

    snapshot = {
        "timestamp": timestamp,
        "containers": containers
    }

    redis_client.lpush(
        "container_metrics",
        json.dumps(snapshot)
    )

    redis_client.ltrim("container_metrics", 0, 99)



@main.route("/")
def home():
    return render_template("index.html")

@main.route("/api/health")
def health():
    try:
        redis_client.ping()
        return jsonify({
            "status": "healthy",
            "redis": "connected"
            })
    except Exception as error:
        return jsonify({
            "status": "unhealthy",
            "error": str(error)
        }), 503
    
@main.route("/api/containers")
def containers():
    try: 
        results = get_container_info()

        # Save the latest metrics in Redis
        save_container_metrics(results)   

        return jsonify(results)
    
    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500


@main.route("/api/metrics/history")
def metrics_history():
    try:
        # Retrieve the latest 100 snapshots from Redis
        snapshots = redis_client.lrange("container_metrics", 0, 99)

        # Convert JSON strings back into Python dictionaries
        history = [
            json.loads(snapshot)
            for snapshot in snapshots
        ]

        return Response(
            json.dumps(history, indent=4),
            mimetype="application/json"
        )

    except Exception as error:
        return jsonify({"error": str(error)}), 500

