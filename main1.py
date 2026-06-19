from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv
from fastapi.responses import FileResponse
import os

load_dotenv()

app = FastAPI(title="AI Email Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

class EmailRequest(BaseModel):
    purpose: str
    tone: str

class RewriteRequest(BaseModel):
    email: str
    tone: str


@app.get("/")
def home():
    return FileResponse("index.html")


@app.post("/generate-email")
def generate_email(data: EmailRequest):

    prompt = f"""
    Write a professional email.

    Purpose:
    {data.purpose}

    Tone:
    {data.tone}

    Include:
    - Subject
    - Greeting
    - Body
    - Closing
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return {
        "email":
        response.choices[0].message.content
    }


@app.post("/rewrite-email")
def rewrite_email(data: RewriteRequest):

    prompt = f"""
    Rewrite this email in a
    {data.tone} tone.

    Email:

    {data.email}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "email":
        response.choices[0].message.content
    }