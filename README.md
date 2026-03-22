# Candidate API (FastAPI + MongoDB Atlas)

Built using **FastAPI + MongoDB Atlas**. Resume parsing uses **pdfplumber**.

## Setup

### 1) Create and activate a virtual environment (recommended)

PowerShell:

```powershell
cd D:\AimPloy\candidate-api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies

```powershell
pip install -r requirements.txt
```

### 3) Set MongoDB connection string

Set `MONGO_URI` (recommended: do not hardcode secrets in code):

```powershell
$env:MONGO_URI="mongodb+srv://<user>:<password>@<cluster>/?appName=<appName>"
```

Notes:
- If Atlas won’t connect, check **Network Access / IP allowlist** and credentials.

## Run

```powershell
uvicorn app.main:app --reload
```

Open Swagger docs at `http://127.0.0.1:8000/docs`.

## Demo flow (docs-driven)

### 1) Create candidate

`POST /candidates`

```json
{
  "name": "Ejaz",
  "email": "ejaz@gmail.com"
}
```

### 2) Upload resume PDF

`POST /candidates/{id}/upload` and upload a `.pdf`.

### 3) Get candidates

`GET /candidates`

## Common errors

- **ObjectId error**: ensure `candidate_id` is a valid MongoDB ObjectId string.
- **Mongo not connecting**: check Atlas password and IP allowlist.
- **PDF not reading**: try a different resume PDF (text extraction varies by PDF type).

