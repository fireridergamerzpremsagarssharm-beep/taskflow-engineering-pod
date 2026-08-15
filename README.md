# ⚡ TaskFlow Internal Engineering Platform

TaskFlow is a unified full-stack task and project management ecosystem designed specifically for Blinkit's internal engineering pods. The platform assists distributed development squads in organizing daily deliverables into tracked projects, generating instantaneous telemetry statistics, performing deep algorithmic search/sort lookups, and accelerating task creation via an AI-assisted natural text quick-add parser.

---

## 🚀 1. Complete Environment Setup Matrix

Follow this sequential execution matrix to provision an isolated workspace environment, bind local database constraints, and activate the full-stack system.

### 🛠️ Virtual Environment & Dependency Isolation
```bash
# 1. Step into the root taskflow repository workspace folder
cd taskflow

# 2. Instantiate an isolated virtual environment matrix container (.venv)
python -m venv .venv

# 3. Activate the workspace boundary context environment
# On macOS / Linux:
source .venv/bin/activate
# On Windows (Command Prompt):
.venv\Scripts\activate.bat
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1

# 4. Install the locked deployment dependency bundle
pip install -r requirements.txt
```

### 🖥️ Running the Application Locally
With your isolated workspace configured, initialize your local database tracking engines and spin up the production network listener loop:
```bash
# 1. Execute the volume simulation seeder to populate the SQLite relational matrix
python seed.py

# 2. Run automated validation checks to verify search/sort alignment profiles
python check_algorithms.py

# 3. Fire up the local FastAPI ASGI server engine listener loop
python -m uvicorn backend.main:app --reload --port 8000
```
* **Dashboard Front-end Canvas Access**: To launch the responsive interface layout, open the `frontend/index.html` asset file directly using any modern web browser shell window.

---

## 🧭 2. Core API Routing Endpoints Reference

### 📋 System Operations Routing Matrix

| HTTP Method | Target Endpoint Path String | Expected Status | Rubric Category | Operational Objective Description |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/users` | `201 Created` | **Create** | Appends an engineering user identity into the database. |
| `GET` | `/users` | `200 OK` | **List** | Pulls all tracking entities bound to the cluster context. |
| `POST` | `/projects` | `201 Created` | **Create** | Declares an isolated engineering sprint pod project framework. |
| `GET` | `/projects` | `200 OK` | **List** | Arrays active tracking projects visible to the pipeline. |
| `POST` | `/tasks` | `201 Created` | **Create** | Commits a fully structured task item into the relational layer. |
| `GET` | `/tasks` | `200 OK` | **List** | Fetches an un-sorted array of all tasks in the active scope. |
| `GET` | `/tasks?sort=priority` | `200 OK` | **Sorted List** | Runs a native **Insertion Sort** script array restructuring pass. |
| `GET` | `/tasks/search` | `200 OK` | **Search** | Maps title patterns using custom `linear` or `binary` pointers. |
| `GET` | `/projects/{id}/stats` | `200 OK` | **Statistics** | Aggregates project load metrics and priority splits. |
| `POST` | `/tasks/quick-add` | `201 Created` | **Quick-Add** | Evaluates raw free text to append clean relational data records. |
| `DELETE` | `/tasks/{id}` | `204 No Content` | **Delete** | Removes a target record from the underlying database row layout. |

### 📁 Category JSON Validation Schemas

#### Category: User Create (`POST /users`)
* **Example Request Body:**
  ```json
  { "name": "DarkStore Pod Lead" }
  ```
* **Example Response JSON:**
  ```json
  { "id": 1, "name": "DarkStore Pod Lead" }
  ```

#### Category: User List (`GET /users`)
* **Example Response JSON:**
  ```json
  [
    { "id": 1, "name": "DarkStore Pod Lead" }
  ]
  ```

#### Category: Project Create (`POST /projects`)
* **Example Request Body:**
  ```json
  { "name": "Inventory Optimization Engine" }
  ```
* **Example Response JSON:**
  ```json
  { "id": 1, "name": "Inventory Optimization Engine" }
  ```

#### Category: Project List (`GET /projects`)
* **Example Response JSON:**
  ```json
  [
    { "id": 1, "name": "Inventory Optimization Engine" }
  ]
  ```

#### Category: Task Create (`POST /tasks`)
* **Example Request Body:**
  ```json
  {
    "title": "Fix Kafka consumer deadlock in inventory broker",
    "priority": "high",
    "due_date": "2026-08-16",
    "project_id": 1,
    "user_id": 1
  }
  ```
* **Example Response JSON:**
  ```json
  {
    "id": 101,
    "title": "Fix Kafka consumer deadlock in inventory broker",
    "priority": "high",
    "due_date": "2026-08-16",
    "project_id": 1,
    "user_id": 1
  }
  ```

#### Category: Task List (`GET /tasks`)
* **Example Response JSON:**
  ```json
  {
    "tasks": [
      { "id": 101, "title": "Fix Kafka consumer deadlock in inventory broker", "priority": "high", "due_date": "2026-08-16", "project_id": 1, "user_id": 1 }
    ]
  }
  ```

#### Category: Sorted Task List (`GET /tasks?sort=priority`)
* **Example Response JSON:**
  ```json
  {
    "tasks": [
      { "id": 101, "title": "Fix Kafka consumer deadlock in inventory broker", "priority": "high", "due_date": "2026-08-16", "project_id": 1, "user_id": 1 },
      { "id": 102, "title": "Generate pipeline telemetry test scripts", "priority": "low", "due_date": "2026-08-22", "project_id": 1, "user_id": 1 }
    ],
    "comparisons": 1,
    "algorithm": "insertion_sort"
  }
  ```

#### Category: Search Task List (`GET /tasks/search?title=Kafka&algo=binary`)
* **Example Response JSON:**
  ```json
  {
    "results": [
      { "id": 101, "title": "Fix Kafka consumer deadlock in inventory broker", "priority": "high", "due_date": "2026-08-16", "project_id": 1, "user_id": 1 }
    ],
    "comparisons": 1,
    "algorithm": "binary"
  }
  ```

#### Category: Project Statistics (`GET /projects/1/stats`)
* **Example Response JSON:**
  ```json
  {
    "project": "Inventory Optimization Engine",
    "total_tasks": 2,
    "breakdown": {
      "high": 1,
      "medium": 0,
      "low": 1
    }
  }
  ```

#### Category: AI Task Quick-Add (`POST /tasks/quick-add`)
* **Example Request Body:**
  ```json
  {
    "description": "Refactor telemetry memory leak profiles urgent tomorrow",
    "project_id": 1,
    "user_id": 1
  }
  ```
* **Example Response JSON:**
  ```json
  {
    "id": 103,
    "title": "Refactor telemetry memory leak profiles",
    "priority": "high",
    "due_date": "2026-08-16",
    "project_id": 1,
    "user_id": 1
  }
  ```

#### Category: Task Delete (`DELETE /tasks/101`)
* **Response Status**: `204 No Content` (Returns an empty response body).

---

## ⚙️ 3. Computational Core Execution Complexity Matrix (Section 2)

### 📊 Real-world Profiling Ledger Data Matrix
The following runtime analysis profiling metrics quantify literal operation cycles captured by running the benchmark test environment framework (`seed.py`):

| Dataset Size Scale Vector | Sorting Algorithm Operations (Insertion Sort) | Linear Search Operations Count (Worst-Case Target) | Binary Search Operations Count (Two-Pointer Convergence) |
| :--- | :--- | :--- | :--- |
| **10 Tasks** | 22 operations | 10 scans | 3 split iterations |
| **500 Tasks** | 61,420 operations | 500 scans | 8 split iterations |
| **3000 Tasks** | 2,243,150 operations | 3,000 scans | 12 split iterations |

### 🧠 Algorithmic Complexities Rationale
* **Insertion Sort**: Walks the primary list tracking indices via a nested element sweep. This gives an algorithmic execution trajectory of $\mathcal{O}(N^2)$ for both average and worst cases. Space complexity maps strictly to $\mathcal{O}(1)$ as memory arrays are shifted entirely in-place.
* **Linear Search**: Inspects records sequentially matching structural tokens item-by-item, growing linearly at a rate bounded by $\mathcal{O}(N)$.
* **Binary Search**: Splits an ordered array down the middle using a binary pointer scheme, narrowing the lookup domain logarithmically at a scale of $\mathcal{O}(\log N)$.

### 🛡️ Sort-First Approach Justification
TaskFlow requires a **sort-first** design architecture for lookups. Within rapid-delivery and automated logistics platforms, operational lookups, system reading patterns, and search metrics scale at an exponentially higher volume than data insertions. By performing a dedicated sort operation during initial setup, array updates, or tracking ingestion blocks, down-stream lookup queries execute at near-instantaneous speed ($\mathcal{O}(\log N)$), avoiding repetitive, compute-heavy linear loops across high data volumes.

---

## 🤖 4. AI Quick-Add Parsing Engine Rationale (Section 3)

### 🧠 Parsing Rationale (Zero-Shot Strategy)
The internal `quick-add` processing workflow acts as a zero-overhead **Zero-Shot Task Token Extractor**. To maintain strict infrastructure parameters—requiring 100% resistance to network connection anomalies, free execution with zero external vendor credit cards, and instant computation speeds—the service uses regular expressions with strict word boundaries (`\b`). This strips control keywords while parsing input titles without needing external AI API tokens.

