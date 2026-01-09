# English Word Recommender API

A FastAPI-based REST API that uses LangChain and Ollama to recommend natural English sentences for a given word.

## Prerequisites

- [Ollama](https://ollama.com/) installed and running.
- `gemma3:4b` model installed:
  ```bash
  ollama pull gemma3:4b
  ```
- [uv](https://github.com/astral-sh/uv) for Python environment management.

## Installation

```bash
uv sync
```

## Running the Server

Start the FastAPI server using `uvicorn`:

```bash
uv run uvicorn main:app --reload
```

The server will be available at `http://127.0.0.1:8000`. You can access the Interactive API docs at `http://127.0.0.1:8000/docs`.

## API Usage

### Recommend Sentences

**Endpoint:** `POST /recommend`

**Request Body:**

```json
{
  "word": "victory"
}
```

**Testing with curl:**

```bash
curl -X POST "http://127.0.0.1:8000/recommend" \
     -H "Content-Type: application/json" \
     -d '{"word": "apple"}'
```

**Sample Response:**

```json
{
  "word": "victory",
  "sentences": [
    "The team celebrated their hard-fought victory with cheers and applause.",
    "Achieving this goal was a personal victory after years of dedication.",
    "Despite the challenges, the underdog finally secured a stunning victory."
  ]
}
```

## GitHub Repository
[https://github.com/hoonlucky7/langchain-word-recommender](https://github.com/hoonlucky7/langchain-word-recommender)
