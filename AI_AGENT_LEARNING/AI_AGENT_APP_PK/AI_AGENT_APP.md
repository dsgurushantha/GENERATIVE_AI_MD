# AI Agent App — Beginner Step-by-Step Guide

> **Living Document:** This guide tracks how the **Personal Assistant AI Agent** in `AI_AGENT_APP_PK` is built and executed step by step. It will be updated as new features (tools, memory, database/Docker, instructions) are added.

---

## What We Are Building

Based on [agent.md](./agent.md), the goal is a **Personal Assistant AI Agent** that will gradually gain:

- Answering normal questions *(Done)*
- Using a calculator tool *(Done — `calculator(expression: str) -> str` with debug logs)*
- Getting the current date / time *(Done — `get_current_time() -> str` in `tools.py`)*
- Getting live weather for any city *(Done — `get_weather(city: str) -> str` via `wttr.in`)*
- Remembering the user & preferences *(Done — PostgreSQL conversation memory via `memory.py` + Docker Compose)*
- Deciding when to use a tool *(Done — Gemini automatic function calling via `client.chats.create` + `chat.send_message`)*
- Executing simple workflows *(Planned)*

### Current Architecture

```mermaid
flowchart LR
    U["User<br/>(terminal input)"] --> APP["app.py<br/>(CLI loop + USER_ID)"]
    APP -->|"initialize_database()"| MEM["memory.py<br/>(psycopg2 CRUD)"]
    APP --> AG["agent.py<br/>(prompt + chats + tools)"]
    AG <-->|"load/save messages"| MEM
    MEM <--> DB[("PostgreSQL 16<br/>docker-compose.yaml<br/>(gemini-agent-db)")]
    CFG["config.py + .env<br/>(API key & DB_* vars)"] -. "loads secrets & settings" .-> AG
    CFG -. "loads DB_* vars" .-> MEM
    AG --> LLM["Gemini API<br/>(gemini-3.5-flash-lite)"]
    LLM <--> TOOLS["tools.py<br/>(calculator, get_current_time, get_weather)"]
    LLM --> AG
    AG --> APP
    APP --> U
```

---

## Progress Tracker

| Step | Component | File | Status |
| :--- | :--- | :--- | :--- |
| 1 | Environment & API Key / DB config | `.env`, `.gitignore`, `config.py` | ✅ Done |
| 2 | Basic Gemini LLM connection (Chats API) | `agent.py` | ✅ Done |
| 3 | Interactive terminal chat loop | `app.py` | ✅ Done |
| 4 | External tools (calculator + type hints + debug logs) | `tools.py`, `agent.py` | ✅ Done |
| 5 | External tools (current date/time + debug logs) | `tools.py`, `agent.py` | ✅ Done |
| 6 | External tools (live weather via `wttr.in`) | `tools.py`, `agent.py` | ✅ Done |
| 7 | Database container (PostgreSQL 16) | `docker-compose.yaml` | ✅ Done |
| 8 | Persistent conversation memory | `memory.py`, `agent.py`, `app.py` | ✅ Done |
| 9 | System instructions / prompt template | `agent.py` | ✅ Done *(inline prompt)* |

---

## Project File Structure

| File | Purpose | Status |
| :--- | :--- | :--- |
| `app.py` | Entry point — initializes Postgres table, sets `USER_ID`, and runs the chat loop until `exit` | ✅ Implemented |
| `agent.py` | Loads recent history from Postgres, builds prompt, attaches tools, calls `gemini-3.5-flash-lite`, saves user & assistant replies | ✅ Implemented |
| `config.py` | Loads `.env` variables (`GEMINI_API_KEY` and `DB_*` settings) and checks that the API key is set | ✅ Implemented |
| `tools.py` | Defines external tool functions (`calculator`, `get_current_time`, `get_weather`) with debug print logs | ✅ Implemented |
| `memory.py` | PostgreSQL helper (`get_connection`, `initialize_database`, `save_message`, `get_recent_messages`) using `psycopg2` | ✅ Implemented |
| `docker-compose.yaml` | Defines the `postgres:16` container (`gemini-agent-db`) with persistent named volume `postgres_data` | ✅ Implemented |
| `.env` | Stores secret values like `GEMINI_API_KEY` and `DB_*` locally *(never share or commit)* | ✅ Local only |
| `.gitignore` | Prevents secret files like `.env` from being pushed to Git | ✅ Present |
| `requirements.txt` | Lists dependencies (`google-genai`, `python-dotenv`, `psycopg2-binary`) | ✅ Present |
| `agent.md` | Notes listing the 8 core components of an AI agent and target features | ✅ Notes |

---

## Prerequisites

Before running the app on **Windows PowerShell**, make sure you have:

1. **Docker Desktop** — open and running (needed for PostgreSQL 16).
2. **DBeaver Community Edition** *(optional, recommended for viewing saved chats)* — free download at [dbeaver.io/download](https://dbeaver.io/download/) (choose the **Windows Installer**).
3. **uv** (Python project & virtual environment manager used by this repo) — verify with `uv --version`.
4. **Gemini API Key** — create one in [Google AI Studio](https://aistudio.google.com/).
5. **Dependencies installed** in the repo's `.venv` (`google-genai`, `python-dotenv`, `psycopg2-binary`).

---

## Step-by-Step Guide (Current Working Version)

### Step 1: Set Up the Python Environment

Go to the **project root** and sync dependencies with `uv`:

```powershell
cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD
uv sync
```

> **Do not use `pip install` here.** This repo uses `uv` (`pyproject.toml` + `uv.lock`), so `.venv` does not include `pip`.

If `google-genai` or `python-dotenv` is missing, add them with:

```powershell
uv add google-genai python-dotenv psycopg2-binary
```

---

### Step 2: Configure `.env` (Keep Secrets Out of Code)

Inside `AI_AGENT_LEARNING\AI_AGENT_APP_PK\`, create/update `.env` with your API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here

DB_HOST=localhost
DB_PORT=5432
DB_NAME=agent_memory
DB_USER=agent_user
DB_PASSWORD=agent_password
```

Make sure `.env` is listed in `.gitignore` so it is never committed to Git.

---

### Step 3: Load & Validate Settings in `config.py`

`config.py` reads `.env` and stops early with a clear error if `GEMINI_API_KEY` is missing:

```python
# which LLM we are using
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set")

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
```

**Why this matters:**
- `load_dotenv()` loads key-value pairs from `.env` into environment variables.
- Raising `ValueError` immediately makes missing-key issues easy to catch.

---

### Step 4: Add External Tools in `tools.py`

In Gemini, **tools are just regular Python functions** with:
1. **Type hints** (e.g., `expression: str -> str`) — **required** so `google-genai` can build the tool schema automatically.
2. A clear **docstring** — Gemini reads this to decide *when* to call the tool.

```python
# External world access
# Tools are nothing but functions only.
import urllib.request
import urllib.parse
from datetime import datetime

def calculator(expression: str) -> str:
    """
    Calculate a mathematical expression

    Args:
        expression: The math expression to evaluate, e.g. "45 * 12"
    """
    print(f"\n[DEBUG] 🛠️ Tool 'calculator' called with expression {expression}")
    try:
        result = eval(expression)
        print(f"[DEBUG] ✅ Tool result: {result}")
        return str(result)
    except Exception as e:
        print(f"[DEBUG] ❌ Tool error: {e}")
        return "Unable to calculate the expression"

def get_current_time() -> str:
    """
    Returns the current date and time.
    """
    print("\n[DEBUG] 🛠️ Tool 'get_current_time' called")
    try:
        current_time = datetime.now()
        time_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"[DEBUG] ✅ Tool result: {time_str}")
        return time_str
    except Exception as e:
        print(f"[DEBUG] ❌ Tool error: {e}")
        return "unable to fetch current time"

def get_weather(city: str) -> str:
    """
    Get the current weather for a specified city.

    Args:
        city: The name of the city, e.g. "Mumbai", "London", "New York"
    """
    print(f"\n[DEBUG] 🛠️ tool 'get_weather' called for a city:{city}")
    try:
        encoded_city = urllib.parse.quote(city)
        # format=3 returns a clean string like "Mumbai: ⛅ +32°C"
        url = f"https://wttr.in/{encoded_city}?format=3"
        req = urllib.request.Request(url, headers={"User-Agent": "curl/7.68.0"})

        with urllib.request.urlopen(req, timeout=5) as response:
            result = response.read().decode("utf-8").strip()
            print(f"[DEBUG] ✅ Tool result: {result}")
            return result
    except Exception as e:
        print(f"[DEBUG] ❌ Tool error: {e}")
        return f"unable to fetch weather for {city}"
```

> **Security note:** `eval()` works for learning/local demos, but it can run arbitrary Python code if untrusted text is passed in. Before deploying a real app, replace `eval()` with a safe math parser (for example using Python's `ast` module).

---

### Step 5: Spin Up PostgreSQL & Add Memory (`docker-compose.yaml` + `memory.py`)

`docker-compose.yaml` defines a local **PostgreSQL 16** database container (`gemini-agent-db`) with a persistent named volume (`postgres_data`):

```yaml
services:
  postgres:
    image: postgres:16
    container_name: gemini-agent-db

    environment:
      POSTGRES_USER: agent_user
      POSTGRES_PASSWORD: agent_password
      POSTGRES_DB: agent_memory

    ports:
      - "5432:5432"

    volumes:
      - postgres_data:/var/lib/postgresql/data
volumes:
  postgres_data:
```

Start ("spin up") PostgreSQL from inside `AI_AGENT_APP_PK`:

```powershell
cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\AI_AGENT_LEARNING\AI_AGENT_APP_PK
docker compose up -d
```

What Docker does:
1. Downloads the **`postgres:16`** image (first time only).
2. Creates the `gemini-agent-db` container, database **`agent_memory`**, user **`agent_user`**, password **`agent_password`**, and volume **`postgres_data`**.
3. Starts it in the background (`-d` = detached mode).

Verify it's running:

```powershell
docker ps
```

You should see `gemini-agent-db` with port `0.0.0.0:5432->5432/tcp`. Useful commands:

```powershell
docker compose logs -f   # view live Postgres logs (Ctrl+C to exit logs)
docker compose down      # stop container (data stays safe in postgres_data volume)
```

`memory.py` connects using `psycopg2` and manages the `conversations` table:

```python
# Memory storage -> short term or Long term -> conversation memory(user memory)
import psycopg2

from config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id SERIAL PRIMARY KEY,
            user_id VARCHAR(100),
            role VARCHAR(20),
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    cursor.close()
    connection.close()

def save_message(user_id, role, message):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO conversations (user_id, role, message)
        VALUES (%s, %s, %s)
        """,
        (user_id, role, message)
    )
    connection.commit()
    cursor.close()
    connection.close()

def get_recent_messages(user_id, limit=10):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT role, message
        FROM conversations
        WHERE user_id = %s
        ORDER BY id DESC
        LIMIT %s
        """,
        (user_id, limit)
    )
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    rows.reverse()
    return rows
```

- `initialize_database()` — creates `conversations` if it doesn't exist yet.
- `save_message(user_id, role, message)` — inserts a `"user"` or `"assistant"` row.
- `get_recent_messages(user_id, limit=10)` — fetches the latest 10 rows ordered by `id DESC` (always keeps exact turn order even when timestamps match) and reverses them into chronological order.

---

### Step 6: Build the Agent with Tools & Memory in `agent.py`

`agent.py` loads recent conversation history from Postgres, injects it into `prompt`, sends **`prompt`** (not raw `user_message`!) to Gemini with all 3 tools enabled, and saves both sides of the turn back to Postgres:

```python
# Agent and decision making logic
from google import genai
from config import GEMINI_API_KEY
from tools import (calculator, get_current_time, get_weather)
from memory import save_message, get_recent_messages

client = genai.Client(
    api_key=GEMINI_API_KEY
)

def ask_agent(user_id, user_message):
    previous_messages = get_recent_messages(user_id)

    conversation = ""
    for role, message in previous_messages:
        conversation += f"{role}: {message}\n"

    prompt = f"""
    You are a helpful personal assistant.

    Here is the recent conversation:
    {conversation}

    Current user message:
    {user_message}

    Answer the user naturally.
    Use the available tools when necessary.
    """

    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config={
            "tools": [calculator, get_current_time, get_weather]
        }
    )
    # IMPORTANT: send `prompt` (with conversation history), not `user_message`!
    response = chat.send_message(prompt)

    answer = response.text

    save_message(user_id, "user", user_message)
    save_message(user_id, "assistant", answer)

    return answer
```

> **Model note:** Older examples used `gemini-2.5-flash`, which now returns `404 NOT_FOUND` for new users. This project uses **`gemini-3.5-flash-lite`**.

---

### Step 7: Build the Chat Loop in `app.py`

`app.py` initializes the database table once on startup, sets `USER_ID`, and runs the loop:

```python
# Application run
# Entry point
from agent import ask_agent
from memory import initialize_database

initialize_database()

USER_ID = "student_001"

print("Gemini Agent")
print("Type 'exit' to stop.")

while True:
    user_input = input("\n you:")

    if user_input.lower() == "exit":
        break
    response = ask_agent(USER_ID, user_input)

    print("\n Agent:", response)
```

---

### Step 8: Run the AI Agent

1. Make sure **Docker Desktop** is running and Postgres is up (`docker compose up -d`).
2. Run `app.py` from inside `AI_AGENT_APP_PK`:

```powershell
cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\AI_AGENT_LEARNING\AI_AGENT_APP_PK
uv run .\app.py
```

<details>
<summary>Alternative: Activate <code>.venv</code> manually in PowerShell</summary>

On Windows PowerShell, use `Activate.ps1` (do **not** use `source .\.venv\bin\activate` — that is for Linux/macOS):

```powershell
C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\.venv\Scripts\Activate.ps1
python .\app.py
```

If PowerShell blocks `Activate.ps1`, run this once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
</details>

### Example Interactions

```text
Gemini Agent
Type 'exit' to stop.

 you: my name is guru

 Agent: Hello Guru! It's nice to meet you. How can I help you today?

 you: what is my name

 Agent: Your name is Guru!

 you: what is 245 * 18 + 100?

[DEBUG] 🛠️ Tool 'calculator' called with expression 245 * 18 + 100
[DEBUG] ✅ Tool result: 4510

 Agent: 4510

 you: exit
```

---

### Step 9: View Saved Memory in PostgreSQL with DBeaver

#### 9.1 Download & Install DBeaver
1. Download **DBeaver Community** (free) from [dbeaver.io/download](https://dbeaver.io/download/) → choose **Windows (installer)**.
2. Run the installer with default options and open **DBeaver**.

#### 9.2 Create the PostgreSQL Connection
1. Click the **New Database Connection** icon (top-left plug with `+`) → select **PostgreSQL** → **Next**.
2. Enter these exact details (matching `docker-compose.yaml` and `.env`):

| Field | Value |
| :--- | :--- |
| **Host** | `localhost` |
| **Port** | `5432` |
| **Database** | `agent_memory` *(important — do **not** leave it as `postgres`!)* |
| **Username** | `agent_user` |
| **Password** | `agent_password` |

3. *(Optional)* Under the **PostgreSQL** tab, check **Show all databases** if you want to see both `agent_memory` and `postgres`.
4. Click **Test Connection…**
   - First time only: DBeaver will prompt to download the **PostgreSQL JDBC driver** — click **Download**.

#### 9.3 Fix the `Asia/Calcutta` Timezone Error (Windows + PostgreSQL 16)
If DBeaver shows:
```text
FATAL: invalid value for parameter "TimeZone": "Asia/Calcutta"
```
Fix it using **either** method:

- **Option A (per connection — easiest):**
  1. Right-click **`PostgreSQL@localhost`** → **Edit Connection** (`Alt + Enter`).
  2. Go to **Connection settings** → **Advanced** (or **PostgreSQL** → **Settings**).
  3. Enable **Replace legacy time zone**.
  4. Click **OK** / **Finish** and reconnect.

- **Option B (permanent for all connections):**
  1. Open `dbeaver.ini` (usually `C:\Program Files\DBeaver\dbeaver.ini` or `%LOCALAPPDATA%\DBeaver\dbeaver.ini`).
  2. Add this line at the very bottom:
     ```text
     -Duser.timezone=Asia/Kolkata
     ```
  3. Save and restart DBeaver.

#### 9.4 Inspect Your Saved Conversations
1. Expand: **`agent_memory`** → **`Schemas`** → **`public`** → **`Tables`** → **`conversations`** (press **`F5`** to refresh if needed).
2. Double-click **`conversations`** → open the **Data** tab.
3. Or open **SQL Editor** (`F3`) and run:

```sql
-- View all saved messages in order
SELECT * FROM conversations ORDER BY id;

-- Count messages per user
SELECT user_id, COUNT(*) AS total_messages
FROM conversations
GROUP BY user_id;

-- Clear chat history for a fresh test (careful — deletes rows!)
-- DELETE FROM conversations WHERE user_id = 'student_001';
```

---

## Quick Checklist (For Next Time)

1. Start Docker Desktop
2. `cd C:\Users\Gurushantha\Desktop\GENERATIVE_AI_MD\AI_AGENT_LEARNING\AI_AGENT_APP_PK`
3. Start Postgres: `docker compose up -d`
4. Run: `uv run .\app.py`
5. *(Optional)* Open DBeaver → **`agent_memory`** → **`conversations`** → **Data** (`F5` to refresh)
6. Type `exit` when done *(stop Postgres later with `docker compose down`)*

---

## Common Errors & Fixes

| Error | Cause | Fix |
| :--- | :--- | :--- |
| DBeaver: `FATAL: invalid value for parameter "TimeZone": "Asia/Calcutta"` | Java/Windows sends legacy timezone `Asia/Calcutta`; PostgreSQL 16 expects `Asia/Kolkata` | Enable **Replace legacy time zone** in DBeaver connection settings, or add `-Duser.timezone=Asia/Kolkata` to `dbeaver.ini` and restart. |
| DBeaver shows no `conversations` table (looks empty) | Connected to default `postgres` DB instead of `agent_memory` | Edit connection → change **Database** to `agent_memory` (or enable **Show all databases**), then expand `agent_memory` → `Schemas` → `public` → `Tables`. |
| Agent doesn't remember previous messages (e.g. forgets your name) | `agent.py` called `chat.send_message(user_message)` instead of `chat.send_message(prompt)` | Pass `prompt` (which contains `{conversation}`) to `chat.send_message(prompt)` in `agent.py`. |
| `services.postgres.image:postgres false schema` | Missing space after `image:` in `docker-compose.yaml` (`image:postgres: 16`) | Write `image: postgres:16`, fix `POSTGRESS_DB` → `POSTGRES_DB`, and add colon on `postgres_data:`. |
| `ModuleNotFoundError: No module named 'psycopg2'` | `psycopg2-binary` not installed in `.venv` | Run `uv add psycopg2-binary` and run with `uv run .\app.py`. |
| `ModuleNotFoundError: No module named 'api_basics'` | Editor accidentally auto-imported `response` from another folder when pressing `Tab` | Delete the unused `from api_basics... import response` line in `app.py`. Turn off **Python > Analysis: Auto Import Completions** in Settings (`Ctrl + ,`). |
| `ModuleNotFoundError: No module named 'AI_AGENT_LEARNING'` | Editor accidentally auto-imported `from AI_AGENT_LEARNING.AI_AGENT_APP_PK import tools` in `agent.py` | Delete that line; keep only `from tools import calculator`. |
| `<urlopen error [Errno 11001] getaddrinfo failed>` in `get_weather` | Missing `/` after `wttr.in` (tries to resolve `wttr.inMumbai` instead of `wttr.in/Mumbai`) | Change `f"https://wttr.in{encoded_city}?format=3"` to `f"https://wttr.in/{encoded_city}?format=3"` in `tools.py`. |
| `Agent: ... on December 30, Y.` | Missing `%` before `Y` in `strftime("Y-%m-%d %H:%M:%S")` | Change to `strftime("%Y-%m-%d %H:%M:%S")` in `tools.py`. |
| Debug print literally outputs `f[DEBUG] ... {time_str}` | `f` prefix placed inside the opening quote (`"f[DEBUG]..."`) | Move `f` outside the quote: `print(f"[DEBUG] ✅ Tool result: {time_str}")`. |
| `ValueError: Failed to parse the parameter expression of function calculator` | Missing type hint on tool function parameter (Pydantic sees `inspect._empty`) | Change `def calculator(expression):` to `def calculator(expression: str) -> str:` in `tools.py` and save (`Ctrl + S`). |
| `Direct use of automatic function calling (AFC) in Models.generate_content is not recommended` | Warning when using `tools` with `client.models.generate_content(...)` | Switch to `client.chats.create(...)` + `chat.send_message(user_message)` in `agent.py` *(already done)*. |
| `ClientError: 404 NOT_FOUND ... gemini-2.5-flash is no longer available` | Using a retired/unavailable model name | Update `model=` in `agent.py` to `"gemini-3.5-flash-lite"` |
| `ValueError: GEMINI_API_KEY is not set` | `.env` missing, empty, or running from wrong folder | Confirm `.env` is in `AI_AGENT_APP_PK` with `GEMINI_API_KEY=...`, and `cd` into that folder before running |
| `ModuleNotFoundError: No module named 'google'` or `'dotenv'` | Using global Python instead of `.venv`, or missing packages | Run `uv add google-genai python-dotenv`, then always run with `uv run .\app.py` |
| `source : The term 'source' is not recognized` | Used Linux/macOS venv command on PowerShell | Use `uv run .\app.py`, or activate with `.\.venv\Scripts\Activate.ps1` |
| Red squiggles on `from agent import ...` / `from config import ...` | Editor type checker searches from repo root (`pyproject.toml`) instead of subfolder | Code still runs fine with `uv run .\app.py`. Optionally add a `pyrefly.toml` in `AI_AGENT_APP_PK` with `search-path = ["."]` |

---

## Planned Next Steps

Now that **Tools + Persistent PostgreSQL Memory + DBeaver** are all working, good next milestones are:

1. **Safer Calculator (`tools.py`)** — Replace `eval()` with a safe math parser (e.g., Python's `ast` module).
2. **Long-Term User Preferences (`memory.py`)** — Add a separate `user_preferences` table (name, city, preferred units) alongside `conversations`.
3. **Structured System Prompt (`agent.py`)** — Move persona/rules into Gemini's dedicated `system_instruction` config field.
4. **Clean Up `tools.py`** — Remove unused `genai` / `config` imports and `client` object from `tools.py`.
5. **Migrations (optional)** — Explore Google's **Interactions API** (recommended in Gemini API docs) or build a simple FastAPI/Streamlit UI on top of `ask_agent`.

---

## Update Log

- **2026-12-30 (v7 — Complete PostgreSQL & DBeaver Guide):** Added full `memory.py` code walkthrough, Docker verification commands (`docker ps`, `logs`, `down`), **Step 9** (DBeaver download, JDBC driver prompt, exact connection details for `agent_memory`, `Asia/Calcutta` → `Asia/Kolkata` timezone fix, and verification SQL queries), and updated troubleshooting & next steps.
- **2026-12-30 (v6 — PostgreSQL Memory & Docker Compose):** Fixed `docker-compose.yaml` (`image: postgres:16`, `POSTGRES_DB`, `postgres_data:`), documented `memory.py` (`psycopg2` CRUD + `ORDER BY id DESC`), updated `app.py` (`initialize_database()`, `USER_ID`), and fixed `agent.py` line 45 to pass `prompt` (with saved conversation history) instead of `user_message`.
- **2026-12-30 (v5 — `get_weather` Tool Added):** Added `get_weather(city: str) -> str` using `wttr.in` (`format=3`), registered `[calculator, get_current_time, get_weather]` in `agent.py`, and fixed missing `/` in `https://wttr.in/{encoded_city}?format=3` (which caused DNS error `Errno 11001`).
- **2026-12-30 (v4 — `get_current_time` Tool & Debug Logging):** Added `get_current_time() -> str` and `[DEBUG]` logs to `tools.py`, registered `[calculator, get_current_time]` in `agent.py`, and fixed `strftime("Y-...")` → `strftime("%Y-...")` so the 4-digit year formats properly.
- **2026-12-30 (v3 — Chats API & Tool Schema Working):** Removed unused `AI_AGENT_LEARNING` auto-import from `agent.py`, migrated to `client.chats.create(...)` + `chat.send_message(...)` (clearing the AFC warning), and added `: str -> str` type hints to `calculator` in `tools.py` (verified JSON schema generation).
- **2026-12-30 (v2 — Calculator Tool Added):** Documented `calculator` in `tools.py` and `config={"tools": [calculator]}` in `agent.py`. Flagged 2 issues before running: remove unused `from AI_AGENT_LEARNING.AI_AGENT_APP_PK import tools` in `agent.py` and add `: str` type hint to `calculator(expression: str) -> str` in `tools.py` (required by `google-genai` automatic function calling).
- **2026-12-30 (v1 — Basic Agent Loop):** Created initial guide covering `config.py`, `agent.py` (`gemini-3.5-flash-lite`), and `app.py` CLI loop; documented auto-import fix and Gemini 404 model update.
