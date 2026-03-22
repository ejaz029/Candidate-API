from __future__ import annotations

import shutil
import uuid
from pathlib import Path
from typing import Any

from bson import ObjectId
from fastapi import APIRouter, File, HTTPException, UploadFile
from pymongo.errors import OperationFailure

from app.db import collection
from app.debug_log import log
from app.models import CandidateCreate, utc_now
from app.resume_parser import parse_resume

router = APIRouter()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
UPLOADS_DIR = PROJECT_ROOT / "uploads"


def _str_id(doc: dict[str, Any]) -> dict[str, Any]:
    doc = dict(doc)
    if "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc


def _as_object_id(candidate_id: str) -> ObjectId:
    try:
        return ObjectId(candidate_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid candidate_id") from e


@router.post("/candidates")
def create_candidate(payload: CandidateCreate):
    data = payload.model_dump()
    data["created_at"] = utc_now()
    # #region agent log
    log(
        hypothesis_id="H2",
        location="app/routes.py:create_candidate",
        message="Attempting insert_one into candidates",
        data={"has_email": bool(data.get("email")), "has_name": bool(data.get("name"))},
    )
    # #endregion
    try:
        result = collection.insert_one(data)
        return {"id": str(result.inserted_id)}
    except Exception as e:
        # #region agent log
        log(
            hypothesis_id="H2",
            location="app/routes.py:create_candidate_exception",
            message="insert_one failed",
            data={"exc_type": type(e).__name__, "exc": str(e)[:500]},
        )
        # #endregion
        if isinstance(e, OperationFailure) and (
            "authentication failed" in str(e).lower() or getattr(e, "code", None) == 8000
        ):
            raise HTTPException(status_code=401, detail="MongoDB authentication failed")
        raise HTTPException(status_code=500, detail="Database write failed")


@router.get("/candidates")
def get_candidates():
    return [_str_id(c) for c in collection.find()]


@router.post("/candidates/{candidate_id}/upload")
def upload_resume(candidate_id: str, file: UploadFile = File(...)):
    oid = _as_object_id(candidate_id)

    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename")

    filename_lower = file.filename.lower()
    if not (filename_lower.endswith(".pdf") or (file.content_type or "").lower() == "application/pdf"):
        raise HTTPException(status_code=400, detail="Only PDF uploads are supported")

    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    file_path = UPLOADS_DIR / f"{uuid.uuid4()}.pdf"

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        parsed_data = parse_resume(str(file_path))
    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to parse PDF") from e

    update = {
        "$set": {
            "resume_path": str(file_path.relative_to(PROJECT_ROOT)).replace("\\", "/"),
            "parsed_data": parsed_data,
            "resume_uploaded_at": utc_now(),
        }
    }

    result = collection.update_one({"_id": oid}, update)
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Candidate not found")

    return {"message": "Resume uploaded & parsed", "data": parsed_data}


@router.delete("/candidates/{candidate_id}")
def delete_candidate(candidate_id: str):
    oid = _as_object_id(candidate_id)
    result = collection.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return {"message": "Candidate deleted"}

