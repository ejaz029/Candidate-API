import os

from pymongo import MongoClient

from app.debug_log import log


def _require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing required environment variable: {name}. "
            f"Set it before starting the API."
        )
    return value


MONGO_URI = _require_env("MONGO_URI")

try:
    # #region agent log
    import ssl
    import sys
    from urllib.parse import urlparse

    log(
        hypothesis_id="H1",
        location="app/db.py:client_init",
        message="Initializing MongoClient",
        data={
            "python": sys.version.split()[0],
            "openssl": getattr(ssl, "OPENSSL_VERSION", "unknown"),
            "has_cert_store": hasattr(ssl, "create_default_context"),
            "mongo_uri_has_db": bool((urlparse(MONGO_URI).path or "").strip("/")),
            "mongo_uri_has_percent_encoding": "%" in MONGO_URI,
        },
    )
    # #endregion
except Exception:
    pass

client = MongoClient(MONGO_URI)

db = client["candidate_db"]
collection = db["candidates"]

