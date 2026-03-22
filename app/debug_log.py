from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict

_LOG_PATH = Path(r"d:\AimPloy\.cursor\debug.log")


def log(
    hypothesis_id: str,
    location: str,
    message: str,
    data: Dict[str, Any] | None = None,
    run_id: str = "pre-fix",
) -> None:
    payload: Dict[str, Any] = {
        "id": f"log_{int(time.time() * 1000)}",
        "timestamp": int(time.time() * 1000),
        "runId": run_id,
        "hypothesisId": hypothesis_id,
        "location": location,
        "message": message,
        "data": data or {},
    }
    try:
        _LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with _LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
    except Exception:
        # Never break app behavior due to logging.
        pass

