# Rasa React Chat (Vite + TypeScript)

A minimal, pretty React chat UI that talks to your **Rasa** bot via the **REST channel**.

## Features
- Vite + React + TypeScript
- Connects to `POST {RASA_BASE}/webhooks/rest/webhook`
- Persistent `sender_id` via `localStorage`
- Supports `text`, `image`, and `buttons` from Rasa responses
- No backend required; runs as a static frontend

## Quick Start

1. **Clone / unzip** this project.
2. Create a `.env` file at the root (or copy `.env.example`):
   ```ini
   VITE_RASA_BASE_URL=http://localhost:5005
   VITE_SENDER_ID=
   ```
3. **Install deps** and run dev:
   ```bash
   npm install
   npm run dev
   ```
   The app runs on `http://localhost:5173`.

4. **Make sure Rasa is running** (with REST channel enabled). For local dev the default is `http://localhost:5005`.
   - Endpoint used: `POST /webhooks/rest/webhook`
   - Body: `{ "sender": "<id>", "message": "<text>" }`

5. **Build for production**:
   ```bash
   npm run build
   npm run preview
   ```

## Deploy
- You can deploy the `dist/` folder to any static host (Netlify, Vercel, GitHub Pages, cPanel static site, etc.).
- To host behind a reverse proxy on the same domain as Rasa, set `VITE_RASA_BASE_URL` accordingly (e.g., `https://yourdomain.com`).

## Notes
- If you prefer **Socket.IO** instead of REST, you can swap out `sendToRasa` with a socket client (e.g., `socket.io-client`) and talk to the Rasa `socket.io` connector at `/socket.io/`.
- If your bot returns custom payloads, you can extend the UI in `App.tsx` to render them.

---
MIT © 2025
