from google import genai
from google.genai import types
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel
from typing import Literal, List    
import os
from pathlib import Path
import numpy as np

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("API key is missing.")

client = genai.Client(api_key=api_key)

def generate_doocument_embedding(text):
    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text
    )

    embedding = response.embeddings[0].values
    return embedding
    

documents = [
    {
        "id": 1,
        "text": "how to learn python programming"
    },
    {
        "id": 2,
        "text": "how to prepare for python developer interview"
    },
    {
        "id": 3,
        "text": "Best tourist destinations in India"
    }
]

#sementic search
def consine_similarity(a, b):
    dot_product = np.dot(a, b)
    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)
    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0
    return dot_product / (magnitude_a * magnitude_b)

for document in documents:
    embedding=generate_doocument_embedding(document["text"])
    document["embedding"]=embedding


query = "How do I learn Python programming?"
query_embedding = generate_doocument_embedding(query)

for document in documents:
    score = consine_similarity(query_embedding, document["embedding"])

    print(document["text"], score)

