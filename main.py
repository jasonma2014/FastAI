from fastapi import FastAPI
from openai import OpenAI
import os
from pydantic import BaseModel, Field, EmailStr
from pydantic.v1.class_validators import validator


app = FastAPI()
openai_client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)


@app.get("/")
def root_controller():
    return {"status": "healthy"}

@app.get("/chat")
def chat_controller(prompt: str = "Inspire me"):
    response = openai_client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": prompt}
        ],
    )
    statement = response.choices[0].message.content
    return {"statement": statement}

class UserCreate(BaseModel):
    username: str
    password: str
    
    @validator("password")
    def validate_password(cls, value: str):
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long")
        if not any(char.isdigit() for char in value):
            raise ValueError("Password must contain at least one digit")
        if not any(char.isupper() for char in value):
            raise ValueError("Password must contain at least one uppercase letter")
        return value

@app.post("/users")
def create_user_controller(user: UserCreate):
    return {"username": user.username, "message": "Account successfully created"}

