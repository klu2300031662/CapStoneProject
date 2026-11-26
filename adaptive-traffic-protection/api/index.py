"""
Vercel serverless entry point for the Adaptive Traffic Protection Gateway.

Vercel looks for a FastAPI/ASGI app in api/index.py and routes all
incoming HTTP requests to it. This file simply re-exports the gateway
application so Vercel can find it.

Environment variables required on Vercel:
  APP_A_BASE_URL   – Full URL of the deployed Application A backend
  APP_B_BASE_URL   – Full URL of the deployed Application B backend
  ADMIN_API_KEY    – Secret key for /admin/* endpoints
  GATEWAY_MODE     – "adaptive" or "static" (default: adaptive)
"""

import sys
import os

# Ensure the project root is on the Python path so that
# `gateway`, `controller`, `monitoring`, `protection` packages resolve correctly.
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _root not in sys.path:
    sys.path.insert(0, _root)

# Import the FastAPI application — Vercel will serve this ASGI app.
from gateway.main import app  # noqa: E402  (import after sys.path manipulation)

__all__ = ["app"]
