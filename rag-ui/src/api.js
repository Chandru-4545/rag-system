import axios from "axios";

const BASE = "http://localhost:8000";

export async function askQuestion(question) {
  const { data } = await axios.post(`${BASE}/ask`, { question });
  return data; // { answer, sources }
}

export async function ingestFile(file) {
  const form = new FormData();
  form.append("file", file);
  const { data } = await axios.post(`${BASE}/ingest`, form, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return data; // { status, filename, chunks_indexed }
}

export async function syncConfluence() {
  const { data } = await axios.post(`${BASE}/sync/confluence`);
  return data;
}
