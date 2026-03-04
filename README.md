# YouTube Summarizer

An AI-powered application that summarizes YouTube videos and answers questions about their content using IBM WatsonX and LangChain.

---

## Features

- **Video Summarization** — Paste any YouTube URL and get a concise summary of the video's content
- **Question & Answering** — Ask specific questions about the video and receive context-aware answers using RAG (Retrieval-Augmented Generation)
- **Gradio Web UI** — Simple, interactive browser-based interface
- **FAISS Vector Search** — Efficient semantic search over chunked transcripts for accurate Q&A

---

## Tech Stack

| Component | Technology |
|---|---|
| LLM | IBM WatsonX (`ibm/granite-3-3-8b-instruct`) |
| Embeddings | IBM WatsonX (`ibm/slate-30m-english-rtrvr-v2`) |
| Orchestration | LangChain |
| Vector Store | FAISS |
| Transcript API | `youtube-transcript-api` |
| UI | Gradio |
| Package Manager | Poetry |

---

## Project Structure

```
YouTube-Summarizer/
├── src/
│   ├── initial_setup_for_llm.py          # Credentials, model init, vector index setup
│   ├── llm_function.py                   # Summarization & Q&A logic
│   ├── main_gradio_interface.py          # Gradio UI entry point
│   ├── prompt_templates.py               # LangChain prompt templates
│   └── youtube_transcription_and_processing.py  # Transcript fetching & processing
├── .env                                  # API keys (not committed)
├── .gitignore
├── poetry.lock
└── pyproject.toml                        # Project dependencies
```

---

## Prerequisites

- Python `>=3.11, <3.12`
- [Poetry](https://python-poetry.org/docs/#installation)
- An IBM WatsonX account with API access

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd YouTube-Summarizer
```

### 2. Install dependencies

```bash
poetry install
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
```

> **Note:** Update the `dotenv_path` in `initial_setup_for_llm.py` to point to your `.env` file location, or place the `.env` file in the project root.

### 4. Run the application

```bash
poetry run python src/main_gradio_interface.py
```

The Gradio interface will launch at `http://localhost:7860`.

---

## Usage

1. **Summarize a video** — Paste a YouTube URL into the input box and click **Summarize Video**. The app fetches the English transcript and returns a concise summary.

2. **Ask a question** — After (or instead of) summarizing, type a question about the video in the question box and click **Ask a Question**. The app uses RAG to retrieve the most relevant transcript sections and generate an accurate answer.

> **Supported URLs:** Standard YouTube watch URLs in the format `https://www.youtube.com/watch?v=VIDEO_ID`

---

## How It Works

```
YouTube URL
    │
    ▼
Fetch Transcript (youtube-transcript-api)
    │  Prefers manual captions; falls back to auto-generated
    ▼
Process Transcript (text formatting)
    │
    ├──► Summarization
    │       └── Full transcript → Granite LLM → Summary
    │
    └──► Q&A
            ├── Chunk transcript (RecursiveCharacterTextSplitter)
            ├── Embed chunks (Slate embeddings → FAISS index)
            ├── Retrieve top-k relevant chunks (similarity search)
            └── Generate answer (Granite LLM + RAG prompt)
```

---

## Dependencies

See [`pyproject.toml`](pyproject.toml) for the full list. Key packages:

- `langchain`, `langchain-community`, `langchain-ibm`, `langchain-core`, `langchain-text-splitters`
- `ibm-watsonx-ai`
- `youtube-transcript-api`
- `faiss-cpu`
- `gradio`

---

## Limitations

- Only English transcripts are supported
- Videos without any available English captions (manual or auto-generated) cannot be processed
- YouTube URL must follow the standard `watch?v=` format (shorts and playlist URLs are not currently supported)

