const BASE = import.meta.env.VITE_RASA_BASE_URL || 'http://localhost:5005';

export function getSenderId(): string {
  const forced = import.meta.env.VITE_SENDER_ID
  if (forced && String(forced).trim().length > 0) return String(forced)
  const key = 'rasa_sender_id'
  const existing = localStorage.getItem(key)
  if (existing) return existing
  const id = crypto.randomUUID?.() || Math.random().toString(36).slice(2)
  localStorage.setItem(key, id)
  return id
}

export async function sendToRasa(message: string) {
  const sender = getSenderId()
  const url = BASE.replace(/\/$/, '') + '/webhooks/rest/webhook'
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ sender, message })
  })
  if (!res.ok) {
    const txt = await res.text()
    throw new Error(`Rasa error ${res.status}: ${txt}`)
  }
  return res.json()
}
