"""
App A - Self-contained FastAPI backend for Vercel deployment.
Adaptive Traffic Protection capstone project.

Endpoints:
  GET /health  - health check
  GET /data    - data with configurable base delay
  GET /slow    - data with intentional long delay
"""

import asyncio
import logging
import os
import random
import time
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ---------------------------------------------------------------------------
# Configuration (from environment variables)
# ---------------------------------------------------------------------------
APP_A_DELAY_MS: int = int(os.getenv("APP_A_DELAY_MS", "50"))  # base delay in ms

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [APP-A] [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger("app_a")

# ---------------------------------------------------------------------------
# App state
# ---------------------------------------------------------------------------
_start_time: float = time.monotonic()

# ---------------------------------------------------------------------------
# FastAPI application
# ---------------------------------------------------------------------------
app = FastAPI(
    title="App A",
    description=(
        "Sample backend application A for the Adaptive Traffic Protection project. "
        "Provides stable responses with a configurable base delay."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------
def _fake_payload(request_id: int) -> dict:
    """Build a realistic-looking fake data payload."""
    messages = [
        "Processed sensor reading",
        "Cache lookup completed",
        "Record retrieved from upstream",
        "Aggregation result ready",
        "Scheduled batch item dispatched",
    ]
    return {
        "id": request_id,
        "message": random.choice(messages),
        "value": round(random.uniform(0.0, 1000.0), 4),
        "tags": random.sample(["alpha", "beta", "gamma", "delta", "epsilon"], k=2),
        "processed_at": datetime.now(timezone.utc).isoformat(),
    }


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
@app.get("/health", summary="Health check")
async def health() -> dict:
    """Return service health and current uptime."""
    uptime = time.monotonic() - _start_time
    return {
        "status": "healthy",
        "app": "app_a",
        "uptime_seconds": round(uptime, 3),
        "deployment": "vercel",
    }


@app.get("/data", summary="Fetch data with configurable base delay")
async def get_data() -> dict:
    """
    Returns a fake data payload after a configurable delay.
    The delay is set by the APP_A_DELAY_MS environment variable (default 50 ms).
    """
    delay_s = APP_A_DELAY_MS / 1000.0
    request_id = random.randint(100_000, 999_999)
    logger.info(f"[/data] request_id={request_id}  delay={APP_A_DELAY_MS}ms")
    await asyncio.sleep(delay_s)
    return {
        "app": "app_a",
        "endpoint": "data",
        "delay_ms": APP_A_DELAY_MS,
        "data": _fake_payload(request_id),
    }


@app.get("/slow", summary="Fetch data with an intentional long delay")
async def get_slow() -> dict:
    """
    Always introduces a random delay between 500 ms and 2000 ms to simulate
    a slow upstream dependency or a heavy computation.
    """
    extra_delay_ms = random.randint(500, 2000)
    delay_s = extra_delay_ms / 1000.0
    request_id = random.randint(100_000, 999_999)
    logger.info(f"[/slow] request_id={request_id}  delay={extra_delay_ms}ms")
    await asyncio.sleep(delay_s)
    return {
        "app": "app_a",
        "endpoint": "slow",
        "delay_ms": extra_delay_ms,
        "data": _fake_payload(request_id),
    }
