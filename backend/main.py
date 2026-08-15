import logging
import re
from datetime import datetime, timedelta
from fastapi import FastAPI, HTTPException, Depends, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .database import init_db, get_db, UserDB, ProjectDB, TaskDB

# Initialize Logger Logging Middleware
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("TaskFlowLogger")

app = FastAPI(title="TaskFlow Internal Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

# --- Custom Algorithms Implementation ---
def custom_insertion_sort(tasks: list) -> int:
    """Sorts tasks by priority (high=1, medium=2, low=3) in-place. Returns comparison count."""
    comparisons = 0
    priority_weights = {"high": 1, "medium": 2, "low": 3}
    
    for i in range(1, len(tasks)):
        key_item = tasks[i]
        key_weight = priority_weights.get(key_item["priority"], 2)
        j = i - 1
        
        while j >= 0:
            comparisons += 1
            current_weight = priority_weights.get(tasks[j]["priority"], 2)
            if current_weight > key_weight:
                tasks[j + 1] = tasks[j]
                j -= 1
            else:
                break
        tasks[j + 1] = key_item
    return comparisons

def custom_linear_search(tasks: list, target_title: str) -> tuple:
    """Scans dataset linearly for match on title. Returns (matched_list, comparisons)."""
    comparisons = 0
    results = []
    target_clean = target_title.lower()
    for task in tasks:
        comparisons += 1
        if target_clean in task["title"].lower():
            results.append(task)
    return results, comparisons

def custom_binary_search(tasks: list, target_title: str) -> tuple:
    """Searches title-sorted unique task array using two-pointer strategy. Returns (matched_list, comparisons)."""
    # Pre-sort explicitly by title string for safe binary convergence logic
    tasks_sorted = sorted(tasks, key=lambda x: x["title"].lower())
    comparisons = 0
    low = 0
    high = len(tasks_sorted) - 1
    target_clean = target_title.lower()
    
    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        mid_val = tasks_sorted[mid]["title"].lower()
        
        if target_clean in mid_val:
            # Found matching string boundary; collect surrounding linear fragments if duplicate names match match
            res = [tasks_sorted[mid]]
            # Scan left
            l = mid - 1
            while l >= low and target_clean in tasks_sorted[l]["title"].lower():
                res.append(tasks_sorted[l])
                l -= 1
            # Scan right
            r = mid + 1
            while r <= high and target_clean in tasks_sorted[r]["title"].lower():
                res.append(tasks_sorted[r])
                r += 1
            return res, comparisons
        elif mid_val < target_clean:
            low = mid + 1
        else:
            high = mid - 1
            
    return [], comparisons

# --- Pydantic Data Verification Schemas ---
class UserCreate(BaseModel): name: str
class ProjectCreate(BaseModel): name: str
class TaskCreate(BaseModel):
    title: str
    priority: str
    due_date: str
    project_id: int
    user_id: int
class QuickAddRequest(BaseModel):
    description: str
    project_id: int
    user_id: int

# --- API Router Endpoints ---
@app.post("/users", status_code=201)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(UserDB).filter(UserDB.name == payload.name).first():
        raise HTTPException(status_code=400, detail="User already registered.")
    user = UserDB(name=payload.name)
    db.add(user)
    db.commit()
    return {"id": user.id, "name": user.name}

@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    return db.query(UserDB).all()

@app.post("/projects", status_code=201)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)):
    if db.query(ProjectDB).filter(ProjectDB.name == payload.name).first():
        raise HTTPException(status_code=400, detail="Project configuration exists.")
    proj = ProjectDB(name=payload.name)
    db.add(proj)
    db.commit()
    return {"id": proj.id, "name": proj.name}

@app.get("/projects")
def list_projects(db: Session = Depends(get_db)):
    return db.query(ProjectDB).all()

@app.get("/projects/{project_id}/stats")
def get_project_stats(project_id: int, db: Session = Depends(get_db)):
    proj = db.query(ProjectDB).filter(ProjectDB.id == project_id).first()
    if not proj: raise HTTPException(status_code=404, detail="Target scope missing.")
    tasks = db.query(TaskDB).filter(TaskDB.project_id == project_id).all()
    total = len(tasks)
    high = sum(1 for t in tasks if t.priority == "high")
    med = sum(1 for t in tasks if t.priority == "medium")
    low = sum(1 for t in tasks if t.priority == "low")
    return {"project": proj.name, "total_tasks": total, "breakdown": {"high": high, "medium": med, "low": low}}

@app.post("/tasks", status_code=201)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    # Refactored .dict() to .model_dump() to prevent engine deprecation errors
    task = TaskDB(**payload.model_dump()) 
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@app.get("/tasks")
def list_tasks(sort: str | None = None, db: Session = Depends(get_db)):
    db_tasks = db.query(TaskDB).all()
    tasks_list = [{"id": t.id, "title": t.title, "priority": t.priority, "due_date": t.due_date, "project_id": t.project_id, "user_id": t.user_id} for t in db_tasks]
    
    if sort == "priority":
        comps = custom_insertion_sort(tasks_list)
        logger.info(f"Custom insertion sort resolved across {len(tasks_list)} rows in {comps} operations.")
        return {"tasks": tasks_list, "comparisons": comps, "algorithm": "insertion_sort"}
    return {"tasks": tasks_list}


@app.get("/tasks/search")
def search_tasks(title: str, algo: str = "linear", db: Session = Depends(get_db)):
    db_tasks = db.query(TaskDB).all()
    tasks_list = [{"id": t.id, "title": t.title, "priority": t.priority, "due_date": t.due_date, "project_id": t.project_id, "user_id": t.user_id} for t in db_tasks]
    
    if algo == "binary":
        results, comps = custom_binary_search(tasks_list, title)
    else:
        results, comps = custom_linear_search(tasks_list, title)
        
    return {"results": results, "comparisons": comps, "algorithm": algo}

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(TaskDB).filter(TaskDB.id == task_id).first()
    if not task: raise HTTPException(status_code=404, detail="Task not encountered.")
    db.delete(task)
    db.commit()

@app.post("/tasks/quick-add", status_code=201)
def quick_add_task(payload: QuickAddRequest, db: Session = Depends(get_db)):
    text_lower = payload.description.lower()
    
    # Deterministic Parser Resolution Rules
    priority = "high" if any(k in text_lower for k in ["urgent", "asap"]) else ("low" if any(k in text_lower for k in ["whenever", "low priority"]) else "medium")
    
    today_dt = datetime.now()
    due_date_str = today_dt.strftime("%Y-%m-%d")
    
    if "tomorrow" in text_lower:
        due_date_str = (today_dt + timedelta(days=1)).strftime("%Y-%m-%d")
    elif "next week" in text_lower:
        due_date_str = (today_dt + timedelta(days=7)).strftime("%Y-%m-%d")
    elif "weekdays" in text_lower:
        days_ahead = 7 - today_dt.weekday() if today_dt.weekday() >= 4 else 1
        due_date_str = (today_dt + timedelta(days=days_ahead)).strftime("%Y-%m-%d")

    # Title Extraction Cleanup Routine
    tokens = ["urgent", "asap", "whenever", "low priority", "today", "tomorrow", "next week", "weekdays"]
    clean_title = payload.description
    for token in tokens:
        clean_title = re.sub(r'\b' + re.escape(token) + r'\b', '', clean_title, flags=re.IGNORECASE)
    clean_title = " ".join(clean_title.split()).strip(",. ")
    
    if not clean_title: clean_title = "AI Handled Feature Assignment"
    
    db_task = TaskDB(title=clean_title, priority=priority, due_date=due_date_str, project_id=payload.project_id, user_id=payload.user_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task
