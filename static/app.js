const listEl = document.getElementById("task-list");
const emptyEl = document.getElementById("empty");
const form = document.getElementById("add-form");
const titleInput = document.getElementById("title");
const dueInput = document.getElementById("due_date");
let currentFilter = "all";

async function api(path, options = {}) {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok && res.status !== 204) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.error || `HTTP ${res.status}`);
  }
  return res.status === 204 ? null : res.json();
}

function applyFilter(tasks) {
  if (currentFilter === "active") return tasks.filter((t) => !t.done);
  if (currentFilter === "done") return tasks.filter((t) => t.done);
  return tasks;
}

function render(tasks) {
  const filtered = applyFilter(tasks);
  listEl.innerHTML = "";
  emptyEl.hidden = filtered.length > 0;
  for (const t of filtered) {
    const li = document.createElement("li");
    li.className = "task" + (t.done ? " done" : "");

    const cb = document.createElement("input");
    cb.type = "checkbox";
    cb.checked = t.done;
    cb.addEventListener("change", () => toggle(t.id, cb.checked));

    const title = document.createElement("span");
    title.className = "title";
    title.textContent = t.title;

    const due = document.createElement("small");
    due.className = "due";
    due.textContent = t.due_date ? `截止 ${t.due_date}` : "";

    const del = document.createElement("button");
    del.className = "secondary outline del-btn";
    del.textContent = "删除";
    del.addEventListener("click", () => remove(t.id));

    li.append(cb, title, due, del);
    listEl.appendChild(li);
  }
}

async function load() {
  const tasks = await api("/api/tasks");
  render(tasks);
}

async function toggle(id, done) {
  await api(`/api/tasks/${id}`, {
    method: "PATCH",
    body: JSON.stringify({ done }),
  });
  load();
}

async function remove(id) {
  await api(`/api/tasks/${id}`, { method: "DELETE" });
  load();
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const title = titleInput.value.trim();
  if (!title) return;
  await api("/api/tasks", {
    method: "POST",
    body: JSON.stringify({
      title,
      due_date: dueInput.value || null,
    }),
  });
  titleInput.value = "";
  dueInput.value = "";
  load();
});

document.querySelectorAll('input[name="filter"]').forEach((r) => {
  r.addEventListener("change", (e) => {
    currentFilter = e.target.value;
    load();
  });
});

load();
