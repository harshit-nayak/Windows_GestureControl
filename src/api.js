const BASE = "http://127.0.0.1:8000";

export async function getGestures() {
  const res = await fetch(`${BASE}/gestures`);
  return res.json();
}

export async function addGesture(data) {
  const res = await fetch(`${BASE}/gestures/add`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return res.json();
}

export async function deleteGesture(data) {
  const res = await fetch(`${BASE}/gestures/delete`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return res.json();
}

export async function getDatasetStats() {
  const res = await fetch(`${BASE}/dataset_stats`);
  return res.json();
}

export async function getModels() {
  const res = await fetch(`${BASE}/models`);
  return res.json();
}

export async function selectModel(name) {
  const res = await fetch(`${BASE}/models/select`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });
  return res.json();
}

export async function startEngine() {
  const res = await fetch(`${BASE}/engine/start`, {
    method: "POST"
  });
  return res.json();
}


export async function startEngine() {
  const res = await fetch(`${BASE}/engine/start`, { method: "POST" });
  return res.json();
}

export async function stopEngine() {
  const res = await fetch(`${BASE}/engine/stop`, { method: "POST" });
  return res.json();
}

