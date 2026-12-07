# AI Chatbot

A local chat application with a React, TypeScript, and Vite frontend and a FastAPI backend. The backend sends chat messages to a locally running [Ollama](https://ollama.com/) instance using the `llama3.2` model.

## Requirements

- Python 3.9 or newer
- Node.js and npm
- [Ollama](https://ollama.com/) with the `llama3.2` model available

## Setup

Open PowerShell in the project root (`aichatbot`) and install the Python dependencies:

```powershell
python -m venv backend/venv
backend/venv/Scripts/Activate.ps1
python -m pip install -r backend/requirements.txt
```

Install the frontend dependencies:

```powershell
cd frontend/frontend
npm install
cd ../..
```

Download the model once and make sure Ollama is running:

```powershell
ollama pull llama3.2
```

## Run

Start the backend in one PowerShell window from the project root:

```powershell
cd backend
venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Start the frontend in a second PowerShell window:

```powershell
cd frontend/frontend
npm run dev
```

Open the URL printed by Vite (usually <http://localhost:5173>). The backend API is at <http://127.0.0.1:8000>.

## Troubleshooting

- If the backend reports that Ollama is not running, start the Ollama application and retry.
- If Ollama reports that the model is missing, run `ollama pull llama3.2`.
- If port 8000 or 5173 is already in use, stop the other process or choose another port. The frontend currently connects to the backend at `http://127.0.0.1:8000`.
