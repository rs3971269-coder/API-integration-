# Gemini Semantic Search

A small Python project that uses the Google Gemini API to create text embeddings and compare them with cosine similarity. The main example searches a short, hard-coded list of documents for text similar to a query.

## Project files

- `main.py` — creates embeddings for three sample documents, embeds a query, and prints each document with its similarity score.
- `main2.py` — an experimental FastAPI chat endpoint using the Gemini API. It is not currently runnable as written: its request model does not define the `messages` field used by the endpoint.
- `images.jpg` — an image asset; it is not used by the Python scripts.
- `.env` — stores your local API key. Do not commit this file.

## Requirements

- Python 3.10 or later
- A Google Gemini API key

## Setup

Open PowerShell in the project directory and activate your virtual environment, or create one:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the packages used by the scripts:

```powershell
python -m pip install google-genai python-dotenv numpy fastapi uvicorn
```

Create a `.env` file in the project directory and add your API key:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
```

Keep the key private. The repository's `.gitignore` excludes `.env` and `.venv`.

## Run semantic search

Run the main example:

```powershell
python main.py
```

The script embeds its sample documents and the query:

> How do I learn Python programming?

It prints each document and its cosine similarity score. Higher scores indicate a closer match; the exact values depend on the embedding model.

Example output shape:

```text
how to learn python programming <similarity score>
how to prepare for python developer interview <similarity score>
Best tourist destinations in India <similarity score>
```

To try a different search, change the `query` value in `main.py`. To search different content, edit the `documents` list.

## FastAPI example status

`main2.py` contains a draft `/ask` endpoint, but it currently accesses `request.messages` even though `chatRequest` does not define that field. Add a messages field to the request model and verify the Gemini model name before running it with Uvicorn.
