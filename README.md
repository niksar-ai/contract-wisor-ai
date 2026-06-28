# Contract Wisor AI — `doc2json` service

A document-intelligence microservice that ingests contracts (PDF, DOCX, PPTX, images),
parses them into structured text/JSON, embeds the content into a vector store, and runs
LLM-powered contract analysis and Q&A.

> Portfolio project. Secrets and environment-specific values have been replaced with
> placeholders — see [Configuration](#configuration).

## What it does

1. **Parse** — extracts text and layout from documents using [`unstructured`](https://github.com/Unstructured-IO/unstructured)
   (OCR via Tesseract, PDF/Office handling via Poppler & LibreOffice).
2. **Embed** — chunks and embeds parsed content into a [ChromaDB](https://www.trychroma.com/) vector store.
3. **Analyze** — runs contract analysis and queries over the embedded content with
   LangChain + OpenAI, returning structured results against a defined schema.

Long-running ingestion is orchestrated as durable workflows with
[Temporal](https://temporal.io/), so parsing/embedding survives restarts and retries.

## Tech stack

| Concern            | Tooling                                                        |
| ------------------ | ------------------------------------------------------------- |
| API                | FastAPI + Uvicorn                                              |
| Workflow engine    | Temporal (`temporalio`) worker                                |
| Document parsing   | `unstructured`, Tesseract OCR, Poppler, LibreOffice           |
| Vector store       | ChromaDB                                                       |
| LLM orchestration  | LangChain + OpenAI                                             |
| Persistence        | PostgreSQL via SQLModel / SQLAlchemy / asyncpg                |
| Packaging          | Poetry (Python 3.9–3.12)                                       |
| Deployment         | Docker, Kubernetes manifests, local docker-compose            |

## Architecture

The service runs the FastAPI app and the Temporal worker together in a single process
(`doc2json/main.py`), so the HTTP API and the durable-workflow worker share one runtime.

```
doc2json/
├── api/          # FastAPI routers — parse / embed / analyze by document id
├── workflow/     # Temporal worker + activities (durable ingestion)
├── service/      # parsing (unstructured), embedding, Chroma, LLM analysis (wisor)
├── db/           # repositories + SQLModel tables
├── schemas/      # request/response and contract-analysis schemas
└── core/         # settings / configuration
```

Key API routes (under the AI router):

- `GET /parse/{id}`   — parse a stored document into structured text
- `GET /embed/{id}`   — embed a parsed document into the vector store
- `GET /analyze/{id}` — run LLM contract analysis over the document

## Getting started

### Prerequisites

- Python 3.9–3.12 and [Poetry](https://python-poetry.org/)
- A running PostgreSQL, ChromaDB, and Temporal (see `local-dev/docker-compose.yml`)
- An OpenAI API key
- System packages for `unstructured`: Tesseract OCR, Poppler, LibreOffice, `libmagic`
  (all installed in the provided `Dockerfile`)

### Run locally

```bash
# 1. Configure environment
cp .env.example .env        # then fill in OPENAI_API_KEY and DB/host values

# 2. Install dependencies
poetry install

# 3. Start the API + Temporal worker
make run                    # poetry run python -m doc2json.main
# or, API only with autoreload:
make run-live
```

The API is served on port `8000` (`http://localhost:8000`), with interactive docs at
`/docs`.

### Run with Docker

```bash
docker build -t contract-wisor-ai .
docker compose -f local-dev/docker-compose.yml up
```

Kubernetes manifests for deploying the service and its dependencies live under
`kubernetes/`.

## Configuration

Configuration is read from environment variables (see `.env.example` / `.envrc.example`):

| Variable                                       | Purpose                          |
| ---------------------------------------------- | -------------------------------- |
| `OPENAI_API_KEY`, `OPENAI_ORG_ID`, `OPENAI_PROJECT_ID` | OpenAI access            |
| `POSTGRES_*`                                   | PostgreSQL connection            |
| `CHROMADB_HOST`, `CHROMADB_PORT`, `CHROMADB_COLLECTION` | ChromaDB vector store    |
| `TEMPORAL_ADDRESS`                             | Temporal frontend address        |

Kubernetes `Secret` manifests are provided as `*.example.yaml` templates — copy them,
fill in base64-encoded values, and apply.

## License

Proprietary — © 2026 Mehmet Sunkur. All rights reserved. This repository is
published for portfolio and demonstration purposes only; no rights to use, copy,
modify, or distribute the code are granted. See [LICENSE](LICENSE).
