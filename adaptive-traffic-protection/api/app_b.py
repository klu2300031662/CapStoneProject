"""
Vercel entry point for Application B.

Deploy this as a SEPARATE Vercel project (or any other Python host).
After deployment, set APP_B_BASE_URL on the gateway's Vercel project
to point to this deployment's URL.

Environment variables:
  APP_B_ADMIN_KEY – Key for /admin/delay and /admin/failure endpoints
"""

import sys
import os

_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _root not in sys.path:
    sys.path.insert(0, _root)

from applications.app_b import app  # noqa: E402

__all__ = ["app"]
