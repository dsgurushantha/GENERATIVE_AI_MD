# RAG Ingestion Guide (Beginner Step-by-Step)

This guide walks you through running the PDF ingestion pipeline (`ingestion.py`) on **Windows PowerShell** from start to finish.

---

## What This Pipeline Does

```mermaid
flowchart LR
    A["hr_policy_detailed_5_pages.pdf"] --> B["01 Load PDF<br/>(utils/loader.py)"]
    B --> C["02 Preprocess Text<br/>(utils/preprocessing.py)"]
    C --> D["03 Chunk Text<br/>(utils/chunking.py)"]
    D --> E["04 Generate Embeddings<br/>(Ollama: nomic-embed-text)"]
    E --> F["05 Store Vectors<br/>(Qdrant: hr_policy_collection)"]
```

| File | Purpose |
| :--- | :--- |
| `ingestion.py` | Main script that runs all 5 steps |
| `config.yaml` | Qdrant and Ollama settings (host, port, collection name, vector size, model names) |
| `hr_policy_detailed_5_pages.pdf` | Input PDF file |
| `utils/loader.py` | Extracts text from the PDF using `pypdf` |
| `utils/preprocessing.py` | Cleans extra newlines and whitespace |
| `utils/chunking.py` | Splits text into overlapping chunks (`chunk_size=500`, `chunk_overlap=100`) |
| `utils/embedding.py` | Calls Ollama (`http://localhost:11434/api/embeddings`) to turn chunks into vectors |
| `utils/vectorstore.py` | Creates the Qdrant collection and uploads the vectors |

---

## Prerequisites

Make sure these are installed on your Windows machine before starting:

1. **Docker Desktop** — open it and wait until it shows as *Running*.
2. **Ollama** — [ollama.com](https://ollama.com/download) (verify with `ollama --version` in PowerShell).
3. **uv** (Python package/environment manager used by this repo) — verify with `uv --version` in PowerShell.

---

## Step 1: Start Qdrant (Vector Database) in Docker

Open **PowerShell** and run:

- **First time only** (creates and starts the container with persistent storage):
  ```powershell
  docker run -d --name qdrant -p 6333:6333 -p 6334:6334 -v qdrant_storage:/qdrant/storage qdrant/qdrant
  ```

- **Next times** (if the container already exists but is stopped):
  ```powershell
  docker start qdrant
  ```

Verify Qdrant is running:
```powershell
docker ps
```
You should see `qdrant` listed with ports `6333` and `6334`. You can also open the dashboard in your browser:
- http://localhost:6333/dashboard

---

## Step 2: Start Ollama (Embedding Server)

In a **PowerShell** window, run:
```powershell
ollama serve
```
Wait until you see:
```text
Listening on 127.0.0.1:11434
```
> **Keep this terminal window open** while running ingestion. (Alternatively, launch the Ollama desktop app from the Start Menu.)

---

## Step 3: Download the Embedding Model

Open a **new PowerShell window** and check which models are already installed:
```powershell
ollama list
```
If `nomic-embed-text` is **not** in the list, download it:
```powershell
ollama pull nomic-embed-text
```
*(This model name matches `ollama.embedding_model` in `config.yaml` and outputs 768-dimensional vectors, matching `qdrant.vector_size: 768`.)*

---

## Step 4: Set Up the Python Environment

In PowerShell, go to the **project root** folder and sync dependencies using `uv`:
```powershell
cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD
uv sync
```
> **Do not use `pip install` here.** This project uses `uv` (`pyproject.toml` + `uv.lock`), so `.venv` does not include `pip`.

If you ever need to add a missing package (for example `qdrant-client`), run:
```powershell
uv add qdrant-client
```

---

## Step 5: Run the Ingestion Script

Move into the `BASIC_TEXT_RAG` folder (important because `ingestion.py` loads `config.yaml` and the PDF from the current directory):
```powershell
cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\RAG_LEARNING\BASIC_TEXT_RAG
```

Run the script with **`uv run`** (recommended — automatically uses the project's `.venv`):
```powershell
uv run python .\ingestion.py
```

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

### Expected Output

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
> - If `pypdf` prints `incorrect startxref pointer(1)` / `parsing for Object Streams`, that is just a harmless warning — the PDF is still read normally.
> - If Ollama runs on CPU, Step 04 may take several seconds.

---

## Step 6: Verify the Data in Qdrant

1. Open http://localhost:6333/dashboard in your browser.
2. Click **Collections** in the left menu.
3. Click **`hr_policy_collection`**.
4. Confirm you see **13 points** (matching `Total chunks: 13`), each with a `text` payload and a `768`-dimension vector.

---

## Configuration & Optional Overrides

Default values are in `config.yaml`:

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

You can override paths and endpoints using PowerShell environment variables before running `ingestion.py`:

```powershell
$env:PDF_PATH = "path\to\another.pdf"
$env:OLLAMA_BASE_URL = "http://localhost:11434"
$env:QDRANT_PORT = "6333"
uv run python .\ingestion.py
```

> **Known typo in `ingestion.py` (line 42):** The host env var currently reads `QRANT_HOST` instead of `QDRANT_HOST`. Use `$env:QRANT_HOST` if overriding the host, or fix that typo to `QDRANT_HOST`.

> **Re-running ingestion:** `setup_collection` in `utils/vectorstore.py` uses `recreate_collection`, so running `ingestion.py` again **deletes and recreates** `hr_policy_collection` cleanly (no duplicate chunks).

---

## Quick Checklist (For Next Time)

Once everything is set up, you only need these 4 commands to re-run ingestion:

1. Start Docker Desktop, then: `docker start qdrant`
2. In terminal 1: `ollama serve`
3. In terminal 2: `cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\RAG_LEARNING\BASIC_TEXT_RAG`
4. Run: `uv run python .\ingestion.py`

---

## Common Errors & Fixes

| Error | Cause | Fix |
| :--- | :--- | :--- |
| `source : The term 'source' is not recognized` | Used Linux/macOS command on Windows PowerShell | Use `uv run python .\ingestion.py`, or activate with `.\.venv\Scripts\Activate.ps1` |
| `ModuleNotFoundError: No module named 'qdrant_client'` | Using global Python instead of `.venv`, or package not installed | Run `uv add qdrant-client` (if missing) and always execute with `uv run python .\ingestion.py` |
| `ConnectionRefusedError` on port `11434` | Ollama server is not running | Start `ollama serve` in another PowerShell window (Step 2) |
| `Exception: embedding not retursned` | `nomic-embed-text` model not pulled | Run `ollama pull nomic-embed-text` (Step 3) |
| `ConnectionRefusedError` / timeout on port `6333` | Qdrant Docker container is stopped | Make sure Docker Desktop is running, then run `docker start qdrant` (Step 1) |
| `FileNotFoundError: 'config.yaml'` | Running script from the wrong folder | `cd` into `RAG_LEARNING\BASIC_TEXT_RAG` first (Step 5) |
| `UnicodeEncodeError` when printing `✅` / `🛫` | Windows console encoding not UTF-8 | Run `$env:PYTHONUTF8=1` before `uv run python .\ingestion.py` |
| `SyntaxError: invalid decimal literal` on imports | Python file names in `utils/` cannot start with digits | Keep files named without leading digits (`loader.py`, `preprocessing.py`, etc.) |

---

## Stopping Services When Done

- **Stop Qdrant:**
  ```powershell
  docker stop qdrant
  ```
- **Stop Ollama:** Press `Ctrl + C` in the `ollama serve` PowerShell window.
