from google import genai
from google.genai import types
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel
from typing import Literal, List    
import os

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("API key is missing.")

client = genai.Client(api_key=api_key)

# response = client.models.generate_content(
#     model="gemini-3.8-flash",
#     contents="Explain FastAPI in simple sentences."
# )

# print(response.text)

app = FastAPI()

# class PromptModel(BaseModel):
#     prompt : str

class chatMessage(BaseModel):
    role : Literal['user','assistant']
    content : str

class chatRequest(BaseModel):
    system_instructions : str = (
        'you are a helpful python tutor.'
        'Explain concepts clearly in examples.'
    )

def to_gemini_contents(messages: list[chatMessage]):
    contents = []

    for message in messages:
        role = ""
        if message.role == 'assistant':
            role = "model"
        else:
            role = "user"

        contents.append(
            types.Content(
                role = role,
                parts = [types.Part(text=message.content)]
            )
        )

        return contents
     
@app.post("/ask")
def ask(request : chatRequest):
    try:
        response = client.models.generate_content(
            model = "gemini-3.8-flash",
            contents = to_gemini_contents(request.messages),
            config = types.GenerateContentConfig(
                system_instructions = request.system_instructions
        )
        )
        if not response.text:
            raise HTTPException(status_code=502, detail="No response from the model.")
        return {"Answer": response.text}
    except Exception:
        raise HTTPException(
            status_code=502, detail="The gemini model is not responding."
        )
        