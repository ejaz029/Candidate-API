# 🚀 Candidate Management API

A backend system built using **FastAPI** and **MongoDB Atlas** that allows creating candidate profiles, uploading resumes, extracting key information (name, email, skills), and storing structured data in a database.

---

## 📌 Features

- Create candidate profiles
- Upload resume (PDF)
- Extract name, email, and skills from resume
- Store data in MongoDB Atlas
- Input validation using Pydantic
- Proper error handling for invalid inputs

---

## 🛠️ Tech Stack

- **FastAPI** – Backend framework
- **MongoDB Atlas** – Cloud database
- **pdfplumber** – PDF text extraction
- **Pydantic** – Data validation

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-github-repo-link>
cd candidate-api
2. Create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
3. Install dependencies
pip install -r requirements.txt
4. Set environment variable
$env:MONGO_URI="mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority"

⚠️ Do NOT hardcode credentials in code. Use environment variables for security.

▶️ Run the Application
uvicorn app.main:app --reload

Open Swagger UI:
👉 http://127.0.0.1:8000/docs

📡 API Endpoints
Method	Endpoint	Description
POST	/candidates	Create a candidate
GET	/candidates	Get all candidates
POST	/candidates/{id}/upload	Upload resume
DELETE	/candidates/{id}	Delete candidate
GET	/	Health check
🧪 Sample Requests & Responses
➤ Create Candidate

Request:

{
  "name": "Ejaz",
  "email": "ejazbelgaum10@gmail.com"
}

Response:

{
  "id": "69bfbabad9bfa8602a0f90ea"
}
➤ Upload Resume

Response:

{
  "message": "Resume uploaded & parsed",
  "data": {
    "name": "Ejaz Belgaum",
    "email": "ejazbelgaum10@gmail.com",
    "skills": ["Python", "SQL", "Machine Learning"]
  }
}
➤ Get Candidates

Response:

[
  {
    "_id": "...",
    "name": "Ejaz",
    "email": "ejazbelgaum10@gmail.com",
    "resume_path": "uploads/...",
    "parsed_data": {
      "name": "Ejaz Belgaum",
      "email": "ejazbelgaum10@gmail.com",
      "skills": ["Python", "SQL"]
    }
  }
]
⚠️ Common Issues
MongoDB connection failed
Check username/password
Ensure IP allowlist includes 0.0.0.0/0
Invalid ObjectId
Ensure correct candidate ID format
PDF parsing issues
Some PDFs may not extract text properly****
