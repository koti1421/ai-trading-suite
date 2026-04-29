const BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api'

export async function getPortfolio() {
  const r = await fetch(`${BASE}/portfolio`)
  if (!r.ok) throw new Error('Failed to load portfolio')
  return r.json()
}

export async function getHistory() {
  const r = await fetch(`${BASE}/history`)
  if (!r.ok) throw new Error('Failed to load history')
  return r.json()
}

export async function getWatchlist() {
  const r = await fetch(`${BASE}/watchlist`)
  if (!r.ok) throw new Error('Failed to load watchlist')
  return r.json()
}

export async function getAnalysis(ticker) {
  const r = await fetch(`${BASE}/analysis?ticker=${encodeURIComponent(ticker)}`)
  if (!r.ok) throw new Error('Failed to load analysis')
  return r.json()
}
