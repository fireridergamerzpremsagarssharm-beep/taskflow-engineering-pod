const BASE_URL = "http://127.0.0.1:8000";

async function bootstrapInitialSeeds() {
    const feedback = document.getElementById("seed_feedback");
    feedback.innerText = "Syncing entities layer configuration profiles...";
    try {
        const uRes = await fetch(`${BASE_URL}/users`, { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({name: "Engineering Pod Lead"}) });
        const pRes = await fetch(`${BASE_URL}/projects`, { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({name: "Blinkit Dark Store Logistics"}) });
        feedback.style.color = "#2ecc40";
        feedback.innerText = "Core structural schemas seeded. Loading tasks metrics view window.";
        loadSystemTasks();
    } catch (e) {
        feedback.style.color = "#ff4136";
        feedback.innerText = "Data framework objects already allocated.";
    }
}

async function loadSystemTasks(sortParam = "") {
    const targetBody = document.getElementById("tasks_target_body");
    const metricsBar = document.getElementById("metrics_bar");
    let url = `${BASE_URL}/tasks`;
    if (sortParam) url += `?sort=${sortParam}`;
    
    try {
        const res = await fetch(url);
        const data = await res.json();
        const tasks = data.tasks || [];
        
        // Update LocalStorage cache for resilient tracking
        localStorage.setItem("taskflow_fallback_cache", JSON.stringify(tasks));
        
        metricsBar.innerText = data.algorithm ? `📊 Engine Engine State: Sorted using [${data.algorithm.toUpperCase()}] executing ${data.comparisons} matrix comparisons.` : "📊 Engine Pipeline State: Balanced distribution array.";
        renderRowsToDOM(tasks);
    } catch (e) {
        metricsBar.innerText = "⚠️ System network tracking down. Serving cached local layout data.";
        const fallback = JSON.parse(localStorage.getItem("taskflow_fallback_cache") || "[]");
        renderRowsToDOM(fallback);
    }
}

function renderRowsToDOM(array) {
    const targetBody = document.getElementById("tasks_target_body");
    targetBody.innerHTML = "";
    array.forEach(t => {
        const row = document.createElement("tr");
        row.innerHTML = `<td>${t.id}</td><td><b>${escapeHTML(t.title)}</b></td><td><span style="color:${t.priority==='high'?'#ff4136':(t.priority==='medium'?'#ffdc00':'#2ecc40')}">${t.priority.toUpperCase()}</span></td><td>${t.due_date}</td><td><button onclick="terminateTask(${t.id})" style="background:#ff4136;color:white;padding:4px 8px;">Delete</button></td>`;
        targetBody.appendChild(row);
    });
}

async function triggerSearchFilter() {
    const query = document.getElementById("search_query").value.trim();
    const algo = document.getElementById("search_algo").value;
    const metricsBar = document.getElementById("metrics_bar");
    if(!query) return loadSystemTasks();
    
    try {
        const res = await fetch(`${BASE_URL}/tasks/search?title=${encodeURIComponent(query)}&algo=${algo}`);
        const data = await res.json();
        metricsBar.innerText = `🔍 Target String Results: Found matching objects utilizing [${data.algorithm.toUpperCase()}] over ${data.comparisons} data iterations.`;
        renderRowsToDOM(data.results || []);
    } catch(e) {
         metricsBar.innerText = "❌ Search parameters failed targeting the cluster.";
    }
}

async function submitQuickAddTask() {
    const promptInput = document.getElementById("ai_prompt");
    const feedback = document.getElementById("ai_feedback");
    if(!promptInput.value.trim()) return;
    
    try {
        const res = await fetch(`${BASE_URL}/tasks/quick-add`, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({ description: promptInput.value, project_id: 1, user_id: 1 })
        });
        if(res.ok) {
            feedback.style.color = "#2ecc40";
            feedback.innerText = "AI parsing rule applied. Task compiled.";
            promptInput.value = "";
            loadSystemTasks();
        }
    } catch (e) {
        feedback.innerText = "Processing error pipeline fault.";
    }
}

async function terminateTask(id) {
    await fetch(`${BASE_URL}/tasks/${id}`, { method: "DELETE" });
    loadSystemTasks();
}

function escapeHTML(str) {
    return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

window.onload = () => { loadSystemTasks(); };
