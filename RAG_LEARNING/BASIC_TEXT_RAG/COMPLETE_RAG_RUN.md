# Complete RAG Guide — Ingestion & Retrieval (Beginner Step-by-Step)

This is the complete, end-to-end guide for running the **Basic Text RAG** project (`ingestion.py` + `query.py`) on **Windows PowerShell**.

It combines [ingestion_run.md](./ingestion_run.md) and [retrieval_run.md](./retrieval_run.md) into one sequential walkthrough so a beginner can understand how RAG works and run everything from zero to getting answers.

---

## How the Complete RAG Process Works

**RAG (Retrieval-Augmented Generation)** has **two phases**:

1. **Phase 1 — Ingestion (Run once, or whenever your PDF changes):**
   Reads your PDF, cleans and splits it into small overlapping chunks, converts each chunk into a numeric vector (embedding), and stores those vectors inside **Qdrant** (a vector database).
2. **Phase 2 — Retrieval & Generation (Run every time you ask a question):**
   Converts your question into a vector using the **same embedding model**, finds the top 3 most similar chunks in Qdrant, and passes them as context to the local LLM (`llama3.2:3b`) so it answers strictly from your document.

### Complete End-to-End Architecture

```mermaid
flowchart TD
    subgraph P1["PHASE 1: INGESTION (ingestion.py) — Build Knowledge Base"]
        A1["hr_policy_detailed_5_pages.pdf"] --> A2["01 Load PDF<br/>(utils/loader.py)"]
        A2 --> A3["02 Preprocess Text<br/>(utils/preprocessing.py)"]
        A3 --> A4["03 Chunk Text<br/>(utils/chunking.py)"]
        A4 --> A5["04 Generate Embeddings<br/>(Ollama: nomic-embed-text)"]
        A5 --> A6[("05 Store Vectors in Qdrant<br/>hr_policy_collection (768-dim)")]
    end

    subgraph P2["PHASE 2: RETRIEVAL & GENERATION (query.py) — Ask Questions"]
        B1["User Question<br/>(input prompt)"] --> B2["Embed Question<br/>(Ollama: nomic-embed-text)"]
        B2 --> B3["Vector Similarity Search<br/>(top 3 matching chunks)"]
        B3 --> B4["Build Prompt<br/>(Retrieved Context + Question)"]
        B4 --> B5["Generate Answer<br/>(Ollama: llama3.2:3b)"]
        B5 --> B6["Print Retrieved Context & Final Answer"]
    end

    A6 -. "Searched during query" .-> B3
```

### Phase 1 Diagram — Ingestion (`ingestion.py`)

```mermaid
flowchart LR
    A["hr_policy_detailed_5_pages.pdf"] --> B["01 Load PDF<br/>(utils/loader.py)"]
    B --> C["02 Preprocess Text<br/>(utils/preprocessing.py)"]
    C --> D["03 Chunk Text<br/>(utils/chunking.py)"]
    D --> E["04 Generate Embeddings<br/>(Ollama: nomic-embed-text)"]
    E --> F["05 Store Vectors<br/>(Qdrant: hr_policy_collection)"]
```

### Phase 2 Diagram — Retrieval & Generation (`query.py`)

```mermaid
flowchart LR
    A["User Question<br/>(input prompt)"] --> B["Embed Question<br/>(Ollama: nomic-embed-text)"]
    B --> C["Vector Search<br/>(Qdrant: top 3 chunks)"]
    C --> D["Build Prompt<br/>(Retrieved Context + Question)"]
    D --> E["Generate Answer<br/>(Ollama: llama3.2:3b)"]
    E --> F["Print Context & Answer"]
```

---

## Project File Structure

| File | Phase | Purpose |
| :--- | :--- | :--- |
| `config.yaml` | Both | Shared settings for Qdrant (host, port, collection, vector size) and Ollama (LLM & embedding models) |
| `hr_policy_detailed_5_pages.pdf` | Ingestion | Source PDF document |
| `ingestion.py` | Ingestion | Main script that runs steps 01–05 to populate Qdrant |
| `utils/loader.py` | Ingestion | Extracts text from every page of the PDF using `pypdf` |
| `utils/preprocessing.py` | Ingestion | Removes extra newlines and whitespace |
| `utils/chunking.py` | Ingestion | Splits text into overlapping chunks (`chunk_size=500`, `chunk_overlap=100`) |
| `utils/embedding.py` | Ingestion | Calls Ollama (`/api/embeddings`) to convert chunks into vectors |
| `utils/vectorstore.py` | Ingestion | Recreates the Qdrant collection and uploads vectors with text payloads |
| `query.py` | Retrieval | Main script that embeds your question, retrieves top 3 chunks from Qdrant, and asks the LLM |

---

## Prerequisites

Install and verify these tools on Windows before starting:

1. **Docker Desktop** — open the app and wait until it shows as *Running*.
2. **Ollama** — [ollama.com](https://ollama.com/download) (check with `ollama --version` in PowerShell).
3. **uv** (Python project & venv manager used by this repo) — check with `uv --version` in PowerShell.

---

## Part A: One-Time Infrastructure & Environment Setup

Do Steps 1–4 in order before running ingestion or queries.

### Step 1: Start Qdrant (Vector Database) in Docker

Open **PowerShell** and run:

- **First time only** (creates the container with persistent named volume):
  ```powershell
  docker run -d --name qdrant -p 6333:6333 -p 6334:6334 -v qdrant_storage:/qdrant/storage qdrant/qdrant
  ```

- **Next times** (container already exists but is stopped):
  ```powershell
  docker start qdrant
  ```

Verify Qdrant is running:
```powershell
docker ps
```
You should see `qdrant` listed with ports `6333` and `6334`. Dashboard URL:
- http://localhost:6333/dashboard

---

### Step 2: Start Ollama (Local Model Server)

In a **PowerShell** window, run:
```powershell
ollama serve
```
Wait until you see:
```text
Listening on 127.0.0.1:11434
```
> **Keep this PowerShell window open** during both ingestion and querying. (Alternatively, launch the Ollama desktop app from the Start Menu.)

---

### Step 3: Download Both Required Ollama Models

Open a **new PowerShell window** and check what models are already installed:
```powershell
ollama list
```

You need **both** models specified in `config.yaml`:

| Role | Model Name | Used By | Size / Notes |
| :--- | :--- | :--- | :--- |
| Embedding model | `nomic-embed-text` | Ingestion & Retrieval | Outputs 768-dim vectors (`qdrant.vector_size: 768`) |
| Chat / LLM model | `llama3.2:3b` | Retrieval only | ~2.0 GB — generates the final answer |

Download whichever is missing:
```powershell
ollama pull nomic-embed-text
ollama pull llama3.2:3b
```
*(Tip: If you already have another LLM installed and prefer to use it, update `ollama.llm_model` in `config.yaml` to match its exact name from `ollama list`.)*

---

### Step 4: Set Up the Python Environment (`uv`)

Go to the **project root** and sync all dependencies:
```powershell
cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD
uv sync
```
> **Do not use `pip install` here.** This project uses `uv` (`pyproject.toml` + `uv.lock`), so `.venv` does not contain `pip`.

If a package is ever missing (e.g., `qdrant-client`), add it with:
```powershell
uv add qdrant-client
```

---

## Part B: Phase 1 — Run Ingestion (`ingestion.py`)

Run this first (and again whenever you update or swap the PDF).

### Step 5: Navigate to `BASIC_TEXT_RAG` and Run `ingestion.py`

> Always run from inside `BASIC_TEXT_RAG` because the scripts load `config.yaml` and the PDF from the current directory.

```powershell
cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\RAG_LEARNING\BASIC_TEXT_RAG
uv run .\ingestion.py
```
*(You can also run `uv run python .\ingestion.py` — both automatically use `.venv`.)*

<details>
<summary>Alternative: Activate <code>.venv</code> manually in PowerShell</summary>

On Windows PowerShell, use `Activate.ps1` (do **not** use `source .\.venv\bin\activate` — that is for Linux/macOS):

```powershell
C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\.venv\Scripts\Activate.ps1
python .\ingestion.py
```

If PowerShell blocks `Activate.ps1`, allow local scripts once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

You will know `.venv` is active when `(.venv)` appears at the start of the prompt.
</details>

#### Expected Ingestion Output

```text
01 Loading PDF...
02 Preprocessing...
03 Chunking...
Total chunks: 13
04 Generating embeddings via Ollama...
05 Connecting Qdrant...
Ingesting vectors...
 ✅ Ingestion is completed
 🛫 Ingestion is completed
```

> **Notes:**
> - `incorrect startxref pointer(1)` / `parsing for Object Streams` from `pypdf` is a harmless warning — all text is still extracted.
> - On CPU, Step 04 may take several seconds to embed the 13 chunks.
> - Re-running `ingestion.py` calls `recreate_collection`, so it cleanly replaces `hr_policy_collection` without creating duplicates.

### Step 6: Verify Vectors in Qdrant Dashboard

1. Open http://localhost:6333/dashboard.
2. Click **Collections** → **`hr_policy_collection`**.
3. Confirm you see **13 points** (matching `Total chunks: 13`), each with a `text` payload and a `768`-dimension vector.

---

## Part C: Phase 2 — Run Retrieval & Ask Questions (`query.py`)

Now that Qdrant holds the embedded chunks, you can query your document.

### Step 7: Run `query.py`

In the same PowerShell window inside `C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\RAG_LEARNING\BASIC_TEXT_RAG`:
```powershell
uv run .\query.py
```

### Step 8: Enter Your Question

When prompted, type a question and press **Enter**:
```text
 Ask a question: how many sick leave are there
```

#### Expected Retrieval & Answer Output

1. **`Retrieved Context:`** — The top 3 matching chunks fetched from Qdrant (`limit=3`):
   ```text
   Retrieved Context:

   ... Leave Policy: Employees are entitled to: 12 Casual Leaves annually 12 Sick Leaves annually 18 Earned Leaves annually ...
   ```
2. **`Answer:`** — The final answer generated by `llama3.2:3b` grounded in that context:
   ```text
   Answer:

   Employees are entitled to 12 Sick Leaves annually.
   ```

> **Note:** On CPU, the **first** answer takes a few seconds while Ollama loads `llama3.2:3b` into memory. Subsequent runs while Ollama stays open are faster.

---

## Sequential Execution Cheat Sheet

Every step in order at a glance:

```text
1. Start Docker Desktop -> docker start qdrant        (first time: docker run ...)
2. Terminal 1           -> ollama serve               (keep this window open)
3. Terminal 2           -> ollama pull nomic-embed-text
                           ollama pull llama3.2:3b    (only needed once)
4. Terminal 2           -> cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD
                           uv sync                    (only needed once / when deps change)
5. Terminal 2           -> cd RAG_LEARNING\BASIC_TEXT_RAG
                           uv run .\ingestion.py      (once, or when PDF changes)
6. Browser (optional)   -> http://localhost:6333/dashboard  (verify hr_policy_collection)
7. Terminal 2           -> uv run .\query.py          (repeat for every question)
```

---

## Configuration & Optional Overrides

Default values live in `config.yaml`:

```yaml
qdrant:
  host: "localhost"
  port: 6333
  collection_name: "hr_policy_collection"
  vector_size: 768

ollama:
  llm_model: "llama3.2:3b"
  embedding_model: "nomic-embed-text"
```

Optional PowerShell environment variable overrides (set before running the script):

```powershell
# Ingestion & Query
$env:OLLAMA_BASE_URL = "http://localhost:11434"
$env:QDRANT_PORT = "6333"

# Ingestion only
$env:PDF_PATH = "path\to\another.pdf"

# Query only
$env:QDRANT_HOST = "localhost"
```

> **Known typo in `ingestion.py` (line 42):** The host env var in `ingestion.py` currently reads `QRANT_HOST` instead of `QDRANT_HOST`. Use `$env:QRANT_HOST` when overriding the host for `ingestion.py`, or fix it to `QDRANT_HOST`. (`query.py` already uses `QDRANT_HOST`.)

> **Tuning retrieval:** To pull more or fewer chunks per question, change `limit=3` inside `client.query_points(...)` in `query.py`.

---

## Common Errors & Fixes

| Error | Phase | Cause | Fix |
| :--- | :--- | :--- | :--- |
| `source : The term 'source' is not recognized` | Setup | Used Linux/macOS activate syntax in PowerShell | Use `uv run .\<script>.py`, or activate with `.\.venv\Scripts\Activate.ps1` |
| `ModuleNotFoundError: No module named 'qdrant_client'` | Both | Running global Python instead of `.venv`, or package missing | Run `uv add qdrant-client` (if missing) and always run with `uv run` |
| `ConnectionRefusedError` on port `11434` | Both | Ollama server is not running | Start `ollama serve` in another PowerShell window (Step 2) |
| `ConnectionRefusedError` / timeout on port `6333` | Both | Qdrant Docker container is stopped | Open Docker Desktop, then run `docker start qdrant` (Step 1) |
| `Exception: embedding not retursned` / embedding error | Both | `nomic-embed-text` model not downloaded | Run `ollama pull nomic-embed-text` (Step 3) |
| `model 'llama3.2:3b' not found` | Retrieval | LLM model not downloaded in Ollama | Run `ollama pull llama3.2:3b` (Step 3) |
| Collection `hr_policy_collection` not found / empty context | Retrieval | Ingestion hasn't been run yet | Run `uv run .\ingestion.py` first (Step 5) |
| `FileNotFoundError: 'config.yaml'` | Both | Script executed from wrong folder | `cd` into `RAG_LEARNING\BASIC_TEXT_RAG` first |
| `UnicodeEncodeError` when printing `✅` / `🛫` | Ingestion | Windows console encoding not UTF-8 | Run `$env:PYTHONUTF8=1` before `uv run .\ingestion.py` |
| `SyntaxError: invalid decimal literal` on imports | Ingestion | Python module names in `utils/` cannot start with digits | Keep files named without leading digits (`loader.py`, `preprocessing.py`, etc.) |
| `ModuleNotFoundError: No module named 'api_basics'` | Retrieval | Accidental auto-import added at top of `query.py` | Keep only `os`, `yaml`, `requests`, and `QdrantClient` imports at the top |
| `NameError: name 'ask_llm' is not defined` | Retrieval | `def ask_llm(...)` indented inside `embed_query()` | Unindent `def ask_llm` and its body to column 0 |
| `query.py` exits immediately with no prompt | Retrieval | `if __name__ == "__main__": main()` indented inside `main()` | Unindent those 2 lines to column 0 |

---

## Stopping Services When Done

- **Stop Qdrant:**
  ```powershell
  docker stop qdrant
  ```
- **Stop Ollama:** Press `Ctrl + C` in the `ollama serve` PowerShell window.
