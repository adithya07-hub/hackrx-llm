from fastapi import FastAPI
from pydantic import BaseModel
import openai
import os

# Load your OpenAI API key (set it as environment variable before running)
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI(title="HackRx LLM Demo")

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def root():
    return {"message": "Welcome to HackRx LLM API"}

@app.post("/chat")
def chat_with_llm(request: PromptRequest):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # You can switch to other models if available
            messages=[{"role": "user", "content": request.prompt}],
            temperature=0.7,
            max_tokens=200
        )
        return {"response": response.choices[0].message["content"]}
    except Exception as e:
        return {"error": str(e)}
