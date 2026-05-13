# Forex Q&A API

A small **FastAPI** service that answers questions about foreign exchange (FX) using **Google Gemini** through **LangChain**. It exposes a single JSON endpoint backed by a few-shot prompt so replies stay in a forex-education style.

## Features

- **POST `/v1/analyse`** — send a natural-language `query`; receive a model-generated answer as plain text.
- **Gemini 2.5 Flash** via `langchain-google-genai`, with startup initialization and retry configuration on app creation.

## Requirements

- **Python 3.10+** (recommended)
- A **Google AI API key** with access to the configured Gemini model

## Setup

1. Create and activate a virtual environment (optional but recommended).

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set your API key (do not commit real keys to git):

   ```bash
   set GOOGLE_API_KEY=your_key_here
   ```

   On macOS/Linux, use `export GOOGLE_API_KEY=your_key_here`.

   You can also store it in a `.env` file and load it with your process manager or a tool like `python-dotenv` if you add that to the project.

## Running the server

From this directory, start Uvicorn with the FastAPI instance named `server` in `app`:

```bash
uvicorn app:server --host 0.0.0.0 --port 8000 --reload
```

Or run the module entrypoint:

```bash
python app.py
```

Interactive API docs are available at **http://127.0.0.1:8000/docs** (Swagger UI) when the app is running.

## API

### `POST /v1/analyse`

**Request body (JSON)**

| Field   | Type   | Description        |
|---------|--------|--------------------|
| `query` | string | User’s FX question |

**Example**

```json
{
  "query": "What is a pip in EUR/USD?"
}
```

**Response (JSON)**

| Field        | Type   | Description           |
|--------------|--------|-----------------------|
| `response`   | string | Model answer          |

## Project layout

| File              | Role                                              |
|-------------------|---------------------------------------------------|
| `app.py`          | FastAPI app, lifespan (model init), Uvicorn entry |
| `routes.py`       | `/v1/analyse` route and LangChain chain           |
| `model_state.py`  | Shared `MODEL` reference set during app startup   |
| `schema.py`       | Pydantic request/response models                  |
| `prompt.py`       | Few-shot prompt template for forex Q&A            |
| `requirements.txt`| Python dependencies                             |
| `forex_project_guide.pdf` | Supplementary project documentation     |

Imports are **flat** (same folder on `PYTHONPATH`). Run Uvicorn from this directory so `app`, `routes`, and `model_state` resolve.

## Disclaimer

This tool is for **educational and informational** use only. It is not financial, trading, or investment advice. FX trading involves substantial risk; always do your own research and consult qualified professionals where appropriate.

## License

Add a license file or note here if you publish this repository.
