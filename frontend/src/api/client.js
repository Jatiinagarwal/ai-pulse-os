const API_BASE = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000';

async function request(path, options = {}) {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
    ...options,
  });

  const text = await res.text();

  let data;
  try {
    data = text ? JSON.parse(text) : {};
  } catch {
    data = { raw: text };
  }

  if (!res.ok) {
    throw new Error(data?.detail || data?.error || `Request failed: ${res.status}`);
  }

  return data;
}

export function runPulse() {
  return request('/api/run-weekly-pulse', {
    method: 'POST',
  });
}

export function getLatest() {
  return request('/api/latest');
}

export function getAssets() {
  return request('/api/assets');
}

export function approveAsset(assetId) {
  return request(`/api/assets/${assetId}/approve`, {
    method: 'POST',
  });
}

export function publishAsset(assetId) {
  return request(`/api/assets/${assetId}/publish`, {
    method: 'POST',
  });
}

export function getPublishingQueue() {
  return request('/api/publishing-queue');
}

export function getAgentTrace(runId) {
  return request(`/api/agent-trace/${runId}`);
}

export function getRuns() {
  return request('/api/runs');
}

export function getRun(runId) {
  return request(`/api/runs/${runId}`);
}