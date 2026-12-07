
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Literal
import httpx

app = FastAPI(title="AI Chatbot API")

# Allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2"


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]


@app.get("/")
def home():
    return {"message": "AI Chatbot API is running"}


@app.post("/chat")
async def chat(request: ChatRequest):

    if not request.messages:
        raise HTTPException(
            status_code=400,
            detail="Please enter a message"
        )

    payload = {
        "model": MODEL_NAME,
        "messages": [
            message.model_dump()
            for message in request.messages
        ],
        "stream": False
    }

    try:
        async with httpx.AsyncClient(timeout=600) as client:

            response = await client.post(
                OLLAMA_URL,
                json=payload
            )

            response.raise_for_status()

            result = response.json()

    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail="Ollama is not running. Please start Ollama."
        )

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="AI response timed out. Please try again."
        )

    except httpx.HTTPStatusError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Ollama error: {error.response.text}"
        )

    except httpx.RequestError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Could not communicate with Ollama: {error}"
        )

    except ValueError:
        raise HTTPException(
            status_code=502,
            detail="Ollama returned an invalid response. Please try again."
        )

    try:
        reply = result["message"]["content"]
    except (KeyError, TypeError):
        raise HTTPException(
            status_code=502,
            detail="Ollama returned an invalid response. Please try again."
        )

    if not isinstance(reply, str):
        raise HTTPException(
            status_code=502,
            detail="Ollama returned an invalid response. Please try again."
        )

    return {"reply": reply}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
