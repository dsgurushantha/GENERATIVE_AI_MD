# guru-api-learning

A hands-on learning repository that walks through **APIs in Python**, from the basics of HTTP and URLs, through building CRUD services with **FastAPI + MongoDB**, to reading enterprise **SAP OData** services, exposing tools through **MCP (Model Context Protocol)**, packaging everything with **Docker**, and the building blocks of **LangGraph** agents.

Each folder is one self-contained "block" of learning. They build on each other, so reading them in the order below works best.

---

## Table of contents

1. [Learning path at a glance](#1-learning-path-at-a-glance)
2. [Repository structure](#2-repository-structure)
3. [Tech stack and dependencies](#3-tech-stack-and-dependencies)
4. [Environment setup](#4-environment-setup)
5. [Block 1: API fundamentals (`api/`)](#5-block-1-api-fundamentals-api)
6. [Block 2: FastAPI + MongoDB CRUD (`api_basics/`)](#6-block-2-fastapi--mongodb-crud-api_basics)
7. [Block 3: CRUD with Pydantic models (`MD_API_Learning/`)](#7-block-3-crud-with-pydantic-models-md_api_learning)
8. [Block 4: Reading SAP systems over OData (`api_basics/`)](#8-block-4-reading-sap-systems-over-odata-api_basics)
9. [Block 5: MCP server (`mcp/`)](#9-block-5-mcp-server-mcp)
10. [Block 6: Docker and deployment (`docker_learning/`)](#10-block-6-docker-and-deployment-docker_learning)
11. [Block 7: LangGraph building blocks (`docker_learning/Langraph.md`)](#11-block-7-langgraph-building-blocks)
12. [Project packaging (`pyproject.toml`, `src/`)](#12-project-packaging-pyprojecttoml-src)
13. [Quick endpoint reference](#13-quick-endpoint-reference)
14. [Glossary](#14-glossary)
15. [Known gotchas and things to improve](#15-known-gotchas-and-things-to-improve)
16. [Security notes](#16-security-notes)
17. [What to learn next](#17-what-to-learn-next)

---

## 1. Learning path at a glance

| # | Block | Folder / file | What you learn | Runs on |
|---|-------|---------------|----------------|---------|
| 1 | API fundamentals | `api/` | URL anatomy, HTTP methods, status codes, calling a public OData API with `requests` | n/a (script) |
| 2 | FastAPI + MongoDB CRUD | `api_basics/app.py`, `API_BASICS.ipynb`, `app.md` | Building a CRUD REST API, MongoDB in Docker, Swagger UI | port 8000 |
| 3 | Pydantic-validated CRUD | `MD_API_Learning/` | Request validation with models, two small services | port 8000 |
| 4 | SAP OData readers | `api_basics/ER1_SYSTEM.py`, `I7D_SYSTEM.py` | Calling OData V2 / V4 services with `httpx`, paging, filtering, error mapping | ports 8000 / 8001 |
| 5 | MCP server | `mcp/` | Exposing Python functions as tools for AI clients | stdio |
| 6 | Docker | `docker_learning/` | Images, containers, Dockerfile, commands, deployment lifecycle | n/a (notes) |
| 7 | LangGraph | `docker_learning/Langraph.md` | Nodes, edges, state for agent workflows | n/a (notes) |

---

## 2. Repository structure

```text
GURU_API_LEARNING/
├── README.md                     <- this file
├── pyproject.toml                <- project metadata + dependencies (uv)
├── requirements.txt              <- same dependencies for pip users
├── uv.lock                       <- exact locked versions (uv)
├── .python-version               <- Python version pin for uv (git-ignored)
├── .gitignore                    <- ignores .env, .venv, .vscode, __pycache__, *.pyc
│
├── src/guru_api_learning/
│   └── __init__.py               <- package entry point: main() prints a greeting
│
├── api/                          <- Block 1: API fundamentals
│   ├── api_learn.py              <- notes + a requests call to the Northwind OData API
│   └── leaninglinks.txt          <- URL anatomy examples (domain, path, query)
│
├── api_basics/                   <- Blocks 2 and 4: FastAPI services
│   ├── API_BASICS.ipynb          <- notebook: libraries, venv, Docker, MongoDB, first API
│   ├── app.py                    <- Student CRUD API (FastAPI + MongoDB)
│   ├── app.md                    <- run instructions and function notes for app.py
│   ├── image.png                 <- Swagger UI screenshot
│   ├── prg01.py                  <- "Hello World" test script
│   ├── ER1_SYSTEM.py             <- read-only API for material master data (SAP OData V2)
│   ├── I7D_SYSTEM.py             <- read-only API for exemption requests (SAP OData V4)
│   └── .env                      <- credentials (never commit; git-ignored)
│
├── MD_API_Learning/              <- Block 3: MongoDB CRUD with Pydantic
│   ├── main.py                   <- Student CRUD using plain dict bodies
│   └── orderid.py                <- Order CRUD using a Pydantic model
│
├── mcp/                          <- Block 5: MCP server
│   ├── g1mcp.py                  <- FastMCP server with 3 tools
│   ├── MCP.md                    <- how to run, inspect and connect it
│   └── image.png                 <- MCP Inspector screenshot
│
└── docker_learning/              <- Blocks 6 and 7: notes
    ├── docker.md                 <- Docker concepts, Dockerfile, deployment lifecycle
    ├── docker commands.md        <- Docker CLI cheat sheet
    ├── docker.assets/            <- images used by docker.md
    ├── Langraph.md               <- LangGraph nodes / edges / state
    └── Langraph.assets/          <- images used by Langraph.md
```

---

## 3. Tech stack and dependencies

Python **3.14 or newer** is required (`requires-python = ">=3.14"` in `pyproject.toml`).

### Dependencies used by the code in this repo

| Package | Role in this repo |
|---------|-------------------|
| `fastapi` | Web framework used for every REST service. Provides routing, validation and automatic Swagger docs. |
| `uvicorn` | ASGI server that actually runs a FastAPI app (`uvicorn app:app --reload`). |
| `pymongo` | MongoDB driver. It also provides the `bson` module (`ObjectId`). |
| `requests` | Simple synchronous HTTP client, used in `api/api_learn.py`. |
| `python-dotenv` | Loads credentials from `.env` into environment variables. |
| `mcp[cli]` (<=1.30) | Model Context Protocol SDK. `FastMCP` builds the server, the `[cli]` extra adds `mcp dev` and `mcp run`. |
| `ipykernel` | Lets VS Code / Jupyter run `API_BASICS.ipynb`. |

`httpx` (used by the SAP readers) and `pydantic` (used by `orderid.py`) are **not listed explicitly**. They arrive as dependencies of other packages (`mcp` and `fastapi`). See [gotchas](#15-known-gotchas-and-things-to-improve).

### Dependencies installed for later blocks (not yet used by any code here)

| Package | Intended purpose |
|---------|------------------|
| `streamlit` (1.45.1) | Quick web UIs, for example a chat front end. |
| `hdbcli`, `hana-ml` | Connect to and run ML on SAP HANA Cloud. |
| `langchain-core`, `langchain-classic`, `langchain-community`, `langchain-text-splitters`, `langchain-hana` | LangChain building blocks, document splitting and a HANA vector store, for RAG. |
| `sap-ai-sdk-base`, `sap-ai-sdk-core`, `sap-ai-sdk-gen` | SAP Generative AI Hub SDK for calling LLMs through SAP AI Core. |

These match the topics listed in `docker.md` ("DB Mongo, RAG Chat Bot, AI Agent"). `langgraph` itself is not installed yet.

---

## 4. Environment setup

### 4.1 Prerequisites

- Python 3.14+
- [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`
- Docker Desktop (for MongoDB and the Docker block)
- Network access to the SAP systems (only for Block 4)

### 4.2 Create the environment and install packages

**With uv (recommended)**

```bash
uv sync                       # creates .venv and installs everything from pyproject.toml / uv.lock
uv add <package>              # add a new dependency
uv add -r requirements.txt    # import a requirements file
uv run <command>              # run a command inside the project environment
```

**With pip**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> Every Python project should declare its libraries (`requirements.txt` or `pyproject.toml`) and use a **virtual environment**, so that dependencies of different projects don't clash.

### 4.3 Start MongoDB in Docker (needed for Blocks 2 and 3)

```bash
docker pull mongo:7
docker run -d --name my-mongo -p 27017:27017 -v mongo-data:/data/db mongo:7
```

| Part | Meaning |
|------|---------|
| `-d` | Detached: run in the background so the terminal stays free. |
| `--name my-mongo` | A friendly container name. |
| `-p 27017:27017` | Map host port to container port, so apps reach MongoDB at `localhost:27017`. |
| `-v mongo-data:/data/db` | Named volume: data survives when the container is stopped or recreated. |
| `mongo:7` | Official MongoDB image from Docker Hub. |

Handy follow-ups:

```bash
docker exec -it my-mongo mongosh     # interactive MongoDB shell inside the container
docker stop my-mongo                 # stop (data is kept in the volume)
docker start my-mongo                # start again
```

Connection string used by all apps: `mongodb://localhost:27017`. To add authentication, create the container with `-e MONGO_INITDB_ROOT_USERNAME=... -e MONGO_INITDB_ROOT_PASSWORD=...`.

### 4.4 Credentials file for the SAP readers (Block 4 only)

Create `api_basics/.env` (it is git-ignored). The variable names the code reads are:

```dotenv
# ER1 (OData V2)
SAP_USERNAME=...            # or SAP_USER
SAP_PASSWORD=...
# optional: SAP_BASE_URL=...   SAP_CLIENT=001

# I7D (OData V4)
I7D_USER=...                # or I7D_USERNAME
I7D_PASSWORD=...
# optional: I7D_BASE_URL=...   I7D_CLIENT=001
```

Never put credentials in source files or commit `.env`.

---

## 5. Block 1: API fundamentals (`api/`)

**Goal:** understand what an API call is made of, then make one from Python.

### 5.1 Anatomy of a URL (`leaninglinks.txt`)

```text
https://www.techwithtim.net/courses/python?utm_source=youtube&page=2
\_______________________/ \____________/ \____________________/
        Domain             Path/Endpoint     Query parameters
```

| Part | Example | Meaning |
|------|---------|---------|
| Domain | `www.techwithtim.net` | The server you talk to. |
| Path / endpoint | `/courses/python` | The resource on that server. |
| Query parameters | `?utm_source=youtube&page=2` | Extra `key=value` options, joined by `&`. |
| Base URI | `https://services.odata.org/V3/Northwind/Northwind.svc/` | The root of a service; everything else is appended to it. |

OData examples collected in the file:

- `.../Employees?$format=json` gets all employees as JSON.
- `.../Employees?$filter=EmployeeID eq 1&$format=json` filters rows.
- `.../$metadata` describes the service (entities and fields).

### 5.2 Requests and responses (`api_learn.py`)

- **Request** = method/type + path + body + headers.
- **Response** = status code + body + headers.

| HTTP method | Purpose |
|-------------|---------|
| `GET` | Read data |
| `POST` | Create data |
| `PUT` | Update (replace) data |
| `PATCH` | Update (partially) |
| `DELETE` | Remove data |

| Status code | Meaning |
|-------------|---------|
| `200` | OK |
| `201` | Created |
| `204` | Updated / no content |
| `401` | Unauthorized |
| `404` | Not found |
| `500` | Internal server error |
| `502` | Bad gateway |

Example APIs mentioned: Twitter API, Weather API, Google Maps API.

### 5.3 The script

`api_learn.py` calls the public **Northwind OData** demo service:

```python
url = "https://services.odata.org/V3/Northwind/Northwind.svc/Products(1)?format=json"
response = requests.get(url)
print("Status code:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))
print(response.json())
```

It prints the status code, the `Content-Type` header, and the product as a Python dictionary (`response.json()` parses the JSON body).

Run it with `python api/api_learn.py`.

---

## 6. Block 2: FastAPI + MongoDB CRUD (`api_basics/`)

**Goal:** build a real REST API that stores data in MongoDB.

### 6.1 Concepts

- A **library** is a package of ready-made functions you install instead of writing yourself.
- A **framework** (FastAPI here) gives you the structure for building APIs.
- **CRUD** = Create, Read, Update, Delete, mapped to `POST`, `GET`, `PUT`, `DELETE`.
- **MongoDB vocabulary:** table = *collection*, row = *document*. MongoDB creates a database or collection only when the first document is inserted.
- Every document gets an `_id` (an `ObjectId`) automatically. It works like a primary key and is unique. `ObjectId` is not JSON-serializable, so the code converts it with `str(...)` before returning it.

### 6.2 The notebook (`API_BASICS.ipynb`)

Walks through, step by step:

1. Why libraries and `requirements.txt` matter; creating a venv (`python3 -m venv .venv`, `uv init`, `uv add`).
2. Importing `FastAPI`, `MongoClient`, `ObjectId`.
3. Creating the `FastAPI(...)` app with title, description and version.
4. A Docker command cheat-sheet (images, containers, logs, `exec`).
5. Starting MongoDB with Docker (see [4.3](#43-start-mongodb-in-docker-needed-for-blocks-2-and-3)).
6. Connecting with `MongoClient("mongodb://localhost:27017/")`, listing databases (`list_database_names()`), listing collections, and creating `training_db` by inserting a document into `courses` with `insert_one`.
7. A first `POST /students` endpoint and the note that `uvicorn app:app --reload` serves the UI.

### 6.3 The service (`app.py`)

| Setting | Value |
|---------|-------|
| Title | "Welcome to the world of Student API CRUD Operation" |
| Database | `training_db` |
| Collection | `students` |

| Method | Path | What it does | Key call |
|--------|------|--------------|----------|
| `POST` | `/students` | Insert a student (any JSON object). Returns the new `_id`. | `insert_one` |
| `GET` | `/students/get` | List all students. | `find()` + loop converting `_id` |
| `GET` | `/students/get/{student_id}` | One student by id; `404` if missing. | `find_one({"_id": ObjectId(id)})` |
| `PUT` | `/students/{student_id}` | Update fields of a student; `404` if nothing was modified. | `update_one(..., {"$set": ...})` |
| `DELETE` | `/students/{student_id}` | Delete a student. | `delete_one` |

Key MongoDB functions (from `app.md`):

- `insert_one()` inserts one document.
- `find()` returns a cursor over all matching documents; `find_one()` returns one document or `None`.
- `update_one(filter, {"$set": changes})` changes only the listed fields of the first match.
- `delete_one(filter)` removes the first match.

### 6.4 Running it and using Swagger UI

```bash
# from the repo root
uvicorn api_basics.app:app --reload
# or from inside the folder
cd api_basics && uvicorn app:app --reload
# or with the FastAPI CLI
fastapi dev api_basics/app.py
```

Expected log:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process ...
INFO:     Application startup complete.
```

Then open **http://127.0.0.1:8000/docs** for the interactive Swagger UI.

![Swagger UI](api_basics/image.png)

`uvicorn <file>:<app>`: `<file>` is the Python module name without `.py`, `<app>` is the `FastAPI()` variable inside it. `--reload` restarts the server on every save, which is great for development and should be omitted in production.

Swagger tweaks: `FastAPI(docs_url="/swagger")` moves the UI, `FastAPI(docs_url=None)` disables it. The raw OpenAPI schema is at `/openapi.json`.

---

## 7. Block 3: CRUD with Pydantic models (`MD_API_Learning/`)

Two smaller services following the same CRUD pattern, each in its own database.

### 7.1 `main.py`: Students with plain dictionaries

| Item | Value |
|------|-------|
| Title | "MD API Learning" |
| Database / collection | `gurutest_db` / `testg1` |
| Body type | `dict` (anything goes) |

Endpoints: `POST /students`, `GET /students/get`, `GET /students/get/{student_id}`, `PUT /students/{student_id}`, `DELETE /students/{student_id}`.

Run: `cd MD_API_Learning && uvicorn main:app --reload`

### 7.2 `orderid.py`: Orders with a validated model

| Item | Value |
|------|-------|
| Title | "Order Details API" |
| Database / collection | `order_db` / `orderguru` |
| Body type (create) | `Order` Pydantic model |

```python
class Order(BaseModel):
    name: str
    age: int
    product: str
    email: str
```

**Why Pydantic?** FastAPI validates the request body against the model. A missing field or a wrong type (for example `age: "abc"`) is rejected automatically with a `422` error before your code runs. The model is converted to a dictionary for MongoDB with `.model_dump()`.

Endpoints: `POST /orders`, `GET /orders/get`, `GET /orders/get/{order_id}`, `PUT /orders/{order_id}`, `DELETE /orders/{order_id}`.

Run: `cd MD_API_Learning && uvicorn orderid:app --reload`

### 7.3 Dict vs model at a glance

| | `dict` body | Pydantic model body |
|---|-------------|---------------------|
| Validation | none | automatic, with clear `422` errors |
| Documentation | generic object in Swagger | exact fields shown in Swagger |
| Flexibility | any shape | fixed shape |

---

## 8. Block 4: Reading SAP systems over OData (`api_basics/`)

Two FastAPI services that wrap SAP back-end systems and expose them as simple JSON endpoints. Both are **read-only** and use `httpx` with HTTP Basic authentication, a 30-second timeout, and credentials loaded from `api_basics/.env`.

### 8.1 Shared design

- A `_client()` helper builds the `httpx.Client` and raises `500` if credentials are missing.
- A `_call()` helper performs the GET, adds `sap-client` (and `$format=json` for V2), and **translates failures into clean HTTP errors** (see the table below).
- Query values are escaped for OData string literals by doubling single quotes (`'` becomes `''`) to avoid broken or injected filters.
- `top` is clamped between `1` and `200`, `skip` is never negative.
- `GET /health` is a quick connectivity test that reads one record.

### 8.2 `ER1_SYSTEM.py`: material master (table MARA)

| Item | Value |
|------|-------|
| Protocol | OData **V2**, service `API_PRODUCT_SRV`, entity `A_Product` |
| Response shape | `{"d": {...}}` or `{"d": {"results": [...]}}`; the code returns the `d` part |
| Run | `cd api_basics && uvicorn ER1_SYSTEM:app --reload` (port 8000) |

| Endpoint | Query params | Description |
|----------|--------------|-------------|
| `GET /health` | none | Reads one product (`$top=1`, `$select=Product`). |
| `GET /materials` | `top=20`, `skip=0`, `material_type` | Pages through materials; `material_type` becomes `$filter=ProductType eq '...'` (MARA-MTART). |
| `GET /materials/{material}` | none | One material by number (MARA-MATNR). |

### 8.3 `I7D_SYSTEM.py`: exemption requests

| Item | Value |
|------|-------|
| Protocol | OData **V4**, service `ui_exemptions`, entity `Exemption` |
| Response shape | `{"@odata.context": ..., "value": [...]}` |
| Draft handling | The service is *draft-enabled*, so every query adds `IsActiveEntity eq true` to hide draft copies. |
| Run | `cd api_basics && uvicorn I7D_SYSTEM:app --reload --port 8001` |

| Endpoint | Query params | Description |
|----------|--------------|-------------|
| `GET /health` | none | Reads one active exemption. |
| `GET /exemptions` | `top`, `skip`, `status`, `requester`, `filter`, `orderby`, `select` | Lists exemptions, newest first by default. |
| `GET /exemptions/{exemption_id}` | none | One exemption by `ExemptionIdentifier`; `404` if absent. |

`/exemptions` parameters in detail:

| Param | Default | Meaning |
|-------|---------|---------|
| `status` | empty | Easy filter, e.g. `REQUESTED`, `IN APPROVAL`, `APPROVED`, `REJECTED`. |
| `requester` | empty | Easy filter by requester user id. Can be combined with `status`. |
| `filter` | empty | Advanced: a full OData expression such as `ExemptionStatus eq 'IN APPROVAL'`. A bare word like `REQUESTED` is **not** valid OData. |
| `orderby` | `CreatedAtDateTime desc` | OData `$orderby`. |
| `select` | 14 key fields | OData `$select`. The entity has about 150 fields, so a compact default is used. |

### 8.4 Error mapping

| Situation | ER1 returns | I7D returns |
|-----------|-------------|-------------|
| Credentials missing in `.env` | 500 | 500 |
| Host unreachable / network error | 502 | 502 |
| Wrong user or password | 401 | 401 |
| Redirect to the SSO login page | n/a | 401 (basic auth not accepted) |
| No authorization | passes through | 403 |
| Service inactive / record not found | 404 | 404 |
| Invalid OData expression (`EXPR_PARSER_ERROR`) | n/a | 400 with a hint |
| Any other error | upstream status + first 500 chars | upstream status + first 500 chars |

### 8.5 OData cheat sheet

| Option | Example | Meaning |
|--------|---------|---------|
| `$top` | `$top=20` | Limit rows. |
| `$skip` | `$skip=40` | Skip rows (paging). |
| `$filter` | `$filter=ProductType eq 'FERT'` | Filter rows. |
| `$select` | `$select=Product,ProductType` | Return only these fields. |
| `$orderby` | `$orderby=CreatedAtDateTime desc` | Sort. |
| `$format` | `$format=json` | Response format (V2). |
| `$metadata` | `.../$metadata` | Service description. |

> **Security caveat:** both scripts deliberately disable TLS certificate verification (`verify_mode = CERT_NONE`) to cope with internal certificates. Only do that on trusted internal networks.

---

## 9. Block 5: MCP server (`mcp/`)

**MCP (Model Context Protocol)** is an open protocol that lets AI clients (chat apps, IDE assistants, agents) discover and call *tools* that you write in code.

### 9.1 The server (`g1mcp.py`)

Built with `FastMCP`. Each function decorated with `@mcp.tool()` becomes a tool. The **type hints** and the **docstring** become the tool's schema and description, which the AI client reads.

| Tool | Signature | Behavior |
|------|-----------|----------|
| `calculate_total` | `(quantity: int, price: float) -> float` | Returns `quantity * price`. |
| `get_answer` | `(name: str) -> str` | Looks up an employee's role (`guru`, `surya`, `subhajit`), case-insensitive, else `"employee not found"`. |
| `add_employee` | `(name: str, designation: str) -> str` | Demo: returns a confirmation sentence (does not store anything). |

`mcp.run()` starts the server over **STDIO** (standard input/output) by default.

### 9.2 Run and inspect it

```bash
cd mcp
uv run mcp dev g1mcp.py                       # starts the MCP Inspector in the browser
# or, equivalently, with an explicit command
npx @modelcontextprotocol/inspector uv run --with mcp mcp run g1mcp.py
```

In the Inspector (screenshot below) set:

- **Transport type:** STDIO
- **Command:** `uv`
- **Arguments:** `run --with mcp mcp run g1mcp.py`

Click **Connect**, then use the **Tools** tab to list and call your tools. The history panel shows the protocol messages `initialize` and `tools/list`.

![MCP Inspector](mcp/image.png)

### 9.3 Connecting a client (JSON config)

Clients such as desktop AI apps read a JSON file listing servers:

```json
{
  "mcpServers": {
    "guru-mcp": {
      "command": "uv",
      "args": ["run", "--directory", "/absolute/path/to/GURU_API_LEARNING/mcp", "g1mcp.py"]
    }
  }
}
```

Point `--directory` at the folder that contains `g1mcp.py` (the `mcp/` folder).

---

## 10. Block 6: Docker and deployment (`docker_learning/`)

### 10.1 Why Docker

"It works on my laptop but not on yours" is the classic problem. Docker packs the **app + libraries + dependencies + configuration** into one portable unit called a **container**, so it behaves the same on any machine.

Analogy from the notes: Docker is a **lunchbox**. You don't pack only the food, you pack everything needed to eat it.

![What's in a container](docker_learning/docker.assets/image-2.png)

Containers are portable, lightweight, fast, and pre-packaged with every dependency. If thousands of users hit your app, you can start many containers from the same image to scale out.

### 10.2 Docker vs virtual machines

| | Virtual machine | Docker container |
|---|-----------------|------------------|
| Includes | A full guest OS per app | App + libraries only |
| Layer underneath | Hypervisor + host OS | Docker Engine + host OS kernel |
| Size / start time | Heavy, slow | Light, fast |
| Isolation | Strong (separate OS) | Process-level, shares the host kernel |

### 10.3 The three core objects

```text
Dockerfile  --docker build-->  Image  --docker run-->  Container
(instructions)               (snapshot)               (running app)
```

| Object | Meaning | Analogy |
|--------|---------|---------|
| **Dockerfile** | Text file with the build instructions (the blueprint). | Recipe |
| **Image** | Read-only, packaged, *not running* snapshot of the app. | Class |
| **Container** | A running instance of an image; it "has life". | Object |

One image can start many containers. Official images (Python, MongoDB, nginx...) are published on **Docker Hub**.

### 10.4 Writing a Dockerfile

Steps to think through: choose the base OS/runtime, create a working folder, copy the code and dependency list, install dependencies, expose the port, define the start command.

```dockerfile
FROM python:3.12-slim                 # base image: prebuilt OS + Python
WORKDIR /app                          # working directory inside the container
COPY requirements.txt .               # copy the dependency list first (better layer caching)
RUN pip install --no-cache-dir -r requirements.txt   # install dependencies
COPY app.py .                         # copy the application code
EXPOSE 8000                           # document the port the app listens on
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]   # start command
```

| Instruction | Purpose |
|-------------|---------|
| `FROM` | Base image to start from. |
| `WORKDIR` | Sets (and creates) the working directory. |
| `COPY src dest` | Copies files from your machine into the image. |
| `RUN` | Runs a command at *build* time (e.g. install packages). |
| `EXPOSE` | Documents the listening port. It does not publish it; use `-p` on `docker run`. |
| `CMD` | Command executed when the container *starts*. |

`--host 0.0.0.0` is needed so the server accepts connections from outside the container.

Build and run:

```bash
docker build -t student-api .
docker run -d -p 8000:8000 --name student-api student-api
```

### 10.5 Docker CLI cheat sheet (`docker commands.md`)

**Images**

| Task | Command |
|------|---------|
| List local images | `docker images` |
| Delete an image | `docker rmi <image>` |
| Remove unused images | `docker image prune` |
| Build from a Dockerfile | `docker build -t <name>[:tag] .` |
| Build without cache | `docker build -t <name> . --no-cache` |

**Containers**

| Task | Command |
|------|---------|
| List running containers | `docker ps` |
| List all containers | `docker ps -a` |
| Create and run | `docker run <image>` (pulls from Docker Hub if missing) |
| Run in background | `docker run -d <image>` |
| Custom name | `docker run --name <name> <image>` |
| Port binding | `docker run -p <host_port>:<container_port> <image>` |
| Environment variable | `docker run -e VAR=value <image>` |
| Interactive mode | `docker run -it <image>` (type `exit` to leave) |
| Start / stop | `docker start <name>` / `docker stop <name>` |
| Inspect | `docker inspect <name>` |
| Delete | `docker rm <name>` |

**Troubleshooting**

| Task | Command |
|------|---------|
| View logs | `docker logs <name>` (`-f` to follow) |
| Shell inside a container | `docker exec -it <name> /bin/bash` (or `sh`) |

**Docker Hub**

| Task | Command |
|------|---------|
| Pull | `docker pull <image>[:tag]` |
| Push | `docker push <user>/<image>` |
| Log in / out | `docker login` / `docker logout` |
| Search | `docker search <name>` |

**Volumes** (persistent data)

| Task | Command |
|------|---------|
| List | `docker volume ls` |
| Create / delete | `docker volume create <v>` / `docker volume rm <v>` |
| Named volume | `docker run --volume <v>:<path> <image>` or `--mount type=volume,src=<v>,dest=<path>` |
| Anonymous volume | `docker run --volume <path> <image>` |
| Bind mount (host folder) | `docker run --volume <host_path>:<container_path>` or `--mount type=bind,src=...,dest=...` |
| Remove unused | `docker volume prune` |

**Networks**

| Task | Command |
|------|---------|
| List / create / remove | `docker network ls` / `create <n>` / `rm <n>` |
| Remove unused | `docker network prune` |

![Docker in one page](docker_learning/docker.assets/image.png)

### 10.6 What deployment is

**Deployment** means putting your application somewhere (a server or the cloud) so other people can use it. Docker helps because the image you tested is the same one that runs in production.

Deployment lifecycle from the notes: **Build → Configure → Release → Run and expose → Verify**.

| Step | In practice |
|------|-------------|
| Build | `docker build` produces the image. |
| Configure | Environment variables, secrets, database URLs. |
| Release | Push the image to a registry (e.g. Docker Hub) and ship it to the host. |
| Run and expose | `docker run -p ...` on a server, cloud service or Kubernetes. |
| Verify | Health checks (like `/health` in the SAP services), logs, monitoring. |

Common environments: development, staging, production. Common release strategies: rolling, blue/green, canary, with rollback if something breaks.

Handy tips: keep images small (use a `.dockerignore`), prefer official base images, clean up unused images and containers, and use volumes for persistent data.

---

## 11. Block 7: LangGraph building blocks

LangGraph models an AI workflow or agent as a **graph**. Three concepts are enough to read any LangGraph program (`docker_learning/Langraph.md`).

| Concept | Definition | Examples |
|---------|------------|----------|
| **Node** | A task. Any unit of work. | Call an LLM, call an API, query a database, run Python code. |
| **Edge** | A directed connection between nodes. Defines the order of execution. | Start → Process → End; conditional branches. |
| **State** | Shared memory that every node can read and update. | User input, chat history, database results, previous code. |

![Nodes](docker_learning/Langraph.assets/image-4.png)

**Edges** define the execution flow, pass and transform state from one node to the next, and enable conditional and sequential logic.

![Edges](docker_learning/Langraph.assets/image.png)

**State** is typically a `TypedDict`, shared across all nodes. Updates are immutable (a node returns a new state), which enables long-running, stateful agents:

```python
class AppState(TypedDict):
    user: str
    status: str        # "draft" | "review" | "published"
    result: dict
    timestamp: str
```

![State](docker_learning/Langraph.assets/image-2.png)

![State as shared memory](docker_learning/Langraph.assets/image-3.png)

---

## 12. Project packaging (`pyproject.toml`, `src/`)

| File | Purpose |
|------|---------|
| `pyproject.toml` | Project name (`guru-api-learning`), version `0.1.0`, Python requirement, dependency list, and the build backend (`uv_build`). |
| `uv.lock` | Exact resolved versions so installs are reproducible. |
| `requirements.txt` | Unpinned (mostly) list for `pip` users. |
| `.python-version` | Python version for `uv` (git-ignored). |
| `src/guru_api_learning/__init__.py` | The package. Defines `main()` which prints `Hello from guru-api-learning!`. |

`[project.scripts]` registers a command: after `uv sync`, run `uv run guru-api-learning` to call `guru_api_learning:main`.

`.gitignore` excludes `.env`, `.venv`, `.vscode`, `.python-version`, `__pycache__/` and `*.pyc` so that secrets, local tooling and compiled files never reach GitHub.

---

## 13. Quick endpoint reference

| Service | Start command (folder) | Port | Endpoints |
|---------|------------------------|------|-----------|
| Student CRUD | `uvicorn app:app --reload` (`api_basics/`) | 8000 | `POST /students`, `GET /students/get`, `GET /students/get/{id}`, `PUT /students/{id}`, `DELETE /students/{id}` |
| Student CRUD (dict) | `uvicorn main:app --reload` (`MD_API_Learning/`) | 8000 | same five endpoints |
| Order CRUD | `uvicorn orderid:app --reload` (`MD_API_Learning/`) | 8000 | `POST /orders`, `GET /orders/get`, `GET /orders/get/{id}`, `PUT /orders/{id}`, `DELETE /orders/{id}` |
| ER1 materials | `uvicorn ER1_SYSTEM:app --reload` (`api_basics/`) | 8000 | `GET /health`, `/materials`, `/materials/{material}` |
| I7D exemptions | `uvicorn I7D_SYSTEM:app --reload --port 8001` (`api_basics/`) | 8001 | `GET /health`, `/exemptions`, `/exemptions/{id}` |
| MCP server | `uv run mcp dev g1mcp.py` (`mcp/`) | Inspector UI | tools: `calculate_total`, `get_answer`, `add_employee` |

Services that share a port cannot run at the same time. Use `--port` to run them side by side. Swagger UI is always at `/docs`.

---

## 14. Glossary

| Term | Meaning |
|------|---------|
| API | A defined way for programs to talk to each other. |
| REST | An API style that uses HTTP methods on URLs (resources). |
| Endpoint | A specific URL path of an API. |
| Query parameter | `key=value` option after `?` in a URL. |
| JSON | Text format for structured data, used by most APIs. |
| CRUD | Create, Read, Update, Delete. |
| FastAPI | Python framework for building APIs, with automatic docs and validation. |
| Uvicorn | The server that runs a FastAPI app. |
| Swagger UI / OpenAPI | Interactive docs generated from your code at `/docs` and `/openapi.json`. |
| Pydantic | Library for defining and validating data models. |
| MongoDB | Document database storing JSON-like documents in collections. |
| ObjectId | MongoDB's auto-generated unique `_id`. |
| OData | Standard REST protocol for querying data (`$filter`, `$top`, ...). V2 and V4 differ in response shape. |
| Draft-enabled service | An SAP service where unsaved edits exist as draft rows; filter on `IsActiveEntity`. |
| MCP | Protocol that lets AI clients use tools you expose. |
| STDIO transport | MCP client and server talk through standard input/output. |
| Image / Container | Packaged app snapshot / its running instance. |
| Volume | Docker-managed storage that outlives a container. |
| Deployment | Making an application available to its users. |
| LangGraph | Library for building agent workflows from nodes, edges and state. |

---

## 15. Known gotchas and things to improve

These are observations from reviewing the code, handy as a to-do list.

**Correctness and robustness**

1. **Invalid ids cause a 500.** `ObjectId(some_string)` raises an error if the string is not a valid 24-character hex id, and the apps don't catch it. Validate the id and return `400`/`404`.
2. **Update and delete always report success** in `MD_API_Learning/main.py` and `orderid.py`, even when no document matched. `app.py` is better: it checks `modified_count`. Note that `modified_count == 0` also happens when the document exists but the new values are identical, so `matched_count` is the more accurate check.
3. **Delete in `app.py` has no not-found check** either.
4. **`GET /students/get` style paths** work, but REST convention is `GET /students` and `GET /students/{id}`.
5. **`orderid.py` update takes a raw `dict`** rather than a model, so updates are not validated. A second Pydantic model with optional fields would fix this.
6. **Notebook typo:** in cell 19 the parameter is named `stdent` but used as `student`, which would raise a `NameError` if the endpoint is called.
7. **Stale comment:** the header of `ER1_SYSTEM.py` says `uvicorn i7dexm:app`, but the file is `ER1_SYSTEM.py`, so the right command is `uvicorn ER1_SYSTEM:app`.

**Packaging and environment**

8. **Undeclared dependencies:** `httpx` and `pydantic` are used but not listed in `pyproject.toml` / `requirements.txt`. Add them explicitly.
9. **Duplicate dependency lists:** `pyproject.toml` and `requirements.txt` can drift apart. Pick one as the source of truth (ideally `pyproject.toml` with `uv`).
10. **Python version mismatch:** the project needs Python 3.14+, but the Docker example uses `python:3.12-slim`. Use the same version in both.
11. **MCP config path:** the example JSON in `MCP.md` used the repo root with `g1mcp.py`, but the file lives in `mcp/`. Point `--directory` at the `mcp/` folder.

**Docker**

12. **`localhost` inside a container is the container itself.** If the FastAPI app runs in Docker, `mongodb://localhost:27017` will not reach the MongoDB container. Put both on one Docker network and use the container name as the host (`mongodb://my-mongo:27017`), or use Docker Compose. On Docker Desktop, `host.docker.internal` reaches services on the host.
13. **Make the connection string configurable** with an environment variable (read via `os.getenv` or `python-dotenv`) so the same code works locally and in a container.

---

## 16. Security notes

- **Never commit `.env`.** It is in `.gitignore`. If a secret was ever committed, treat it as leaked: rotate it, because deleting the file later does not remove it from git history.
- The SAP readers **disable TLS verification**. This is acceptable only on trusted internal networks. For anything else, load the proper CA certificate and enable verification.
- Escape user input that goes into OData filters (the code does this by doubling single quotes) and clamp paging values (`top` is limited to 200).
- MongoDB is started **without authentication** in the examples. Fine for local learning, not for shared or production environments; set `MONGO_INITDB_ROOT_USERNAME` / `MONGO_INITDB_ROOT_PASSWORD` and put credentials in `.env`.
- Don't expose the Swagger UI or an unauthenticated API to the public internet.
- Screenshots can leak information (session tokens in URLs, internal bookmarks). Check them before publishing.

---

## 17. What to learn next

- Add authentication (API keys or OAuth2/JWT) to the FastAPI services.
- Write automated tests with `pytest` and FastAPI's `TestClient`.
- Move the MongoDB and API into a **Docker Compose** file so one command starts both.
- Extend the MCP server so its tools call the FastAPI or SAP services, then connect it to an AI client.
- Build a **RAG chatbot**: split documents (`langchain-text-splitters`), store vectors in SAP HANA (`langchain-hana`), call an LLM through the SAP Generative AI Hub SDK, and show it in a `streamlit` UI.
- Build a small **LangGraph agent** that uses these tools, with a `TypedDict` state.
- Add CI/CD (GitHub Actions) to build the Docker image and deploy it.
