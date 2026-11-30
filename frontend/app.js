const API_BASE = "/api/tasks";

const taskForm = document.getElementById("taskForm");
const priorityFilter = document.getElementById("priorityFilter");
const refreshBtn = document.getElementById("refreshBtn");

const lists = {
  "To Do": document.getElementById("list-todo"),
  "In Progress": document.getElementById("list-progress"),
  "Done": document.getElementById("list-done"),
};

const counts = {
  "To Do": document.getElementById("count-todo"),
  "In Progress": document.getElementById("count-progress"),
  "Done": document.getElementById("count-done"),
};

async function fetchTasks() {
  const priority = priorityFilter.value;
  const url = priority ? `${API_BASE}?priority=${encodeURIComponent(priority)}` : API_BASE;
  const res = await fetch(url);
  if (!res.ok) return;
  const tasks = await res.json();
  renderBoard(tasks);
}

function renderBoard(tasks) {
  Object.values(lists).forEach((el) => (el.innerHTML = ""));
  const tally = { "To Do": 0, "In Progress": 0, "Done": 0 };

  tasks.forEach((task) => {
    const col = lists[task.status] || lists["To Do"];
    tally[task.status] = (tally[task.status] || 0) + 1;

    const card = document.createElement("div");
    card.className = "task-card";
    card.innerHTML = `
      <div class="task-card-top">
        <span class="task-title">${escapeHtml(task.title)}</span>
        <span class="priority-pill priority-${task.priority}">${task.priority}</span>
      </div>
      <p class="task-desc">${escapeHtml(task.description || "No description provided.")}</p>
      <div class="task-meta">Assignee: <strong>${escapeHtml(task.assignee)}</strong></div>
      <div class="task-actions">
        <select aria-label="Move stage" onchange="moveTask(${task.id}, this.value)">
          <option value="To Do" ${task.status === "To Do" ? "selected" : ""}>To Do</option>
          <option value="In Progress" ${task.status === "In Progress" ? "selected" : ""}>In Progress</option>
          <option value="Done" ${task.status === "Done" ? "selected" : ""}>Done</option>
        </select>
        <button class="btn-delete" onclick="deleteTask(${task.id})">Delete</button>
      </div>
    `;
    col.appendChild(card);
  });

  Object.keys(counts).forEach((k) => {
    counts[k].textContent = tally[k] || 0;
  });
}

async function moveTask(id, newStatus) {
  await fetch(`${API_BASE}/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ status: newStatus }),
  });
  await fetchTasks();
}

async function deleteTask(id) {
  await fetch(`${API_BASE}/${id}`, { method: "DELETE" });
  await fetchTasks();
}

taskForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const payload = {
    title: document.getElementById("titleInput").value.trim(),
    description: document.getElementById("descInput").value.trim(),
    assignee: document.getElementById("assigneeInput").value.trim() || "Unassigned",
    priority: document.getElementById("priorityInput").value,
    status: document.getElementById("statusInput").value,
  };

  const res = await fetch(API_BASE, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (res.ok) {
    taskForm.reset();
    await fetchTasks();
  }
});

priorityFilter.addEventListener("change", fetchTasks);
refreshBtn.addEventListener("click", fetchTasks);

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

fetchTasks();
