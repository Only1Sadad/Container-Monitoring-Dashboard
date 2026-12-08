"""
This module establishes a connection to a Redis server.

It provides functionality to interact with the Redis database,
enabling storage and retrieval of data for the Container Monitoring Dashboard application.
"""

import os
import redis #type: ignore

redis_client = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    decode_responses=True
)
