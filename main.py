from fastapi import FastAPI
from pydantic import BaseModel
import requests
from fastapi.middleware.cors import CORSMiddleware

API_TOKEN = hf_pxLYeftZmXZdoSLqPCGmkoLbDt-JEGqunzZ
MODEL_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"

headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

@app.post("/riassumi")
def riassumi(data: TextRequest):
    response = requests.post(MODEL_URL, headers=headers, json={"inputs": data.text})
    result = response.json()
    return {"summary": result[0]["summary_text"]}
