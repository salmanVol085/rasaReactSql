import React, { useEffect, useMemo, useRef, useState } from 'react'
import { sendToRasa } from './api'
import type { ChatMessage, RasaResponseMessage } from './types'

function BotAvatar() {
  return (
    <div className="avatar" title="Rasa Bot">🤖</div>
  )
}
function UserAvatar() {
  return (
    <div className="avatar" title="You">🧑</div>
  )
}

function formatTime(ts: number) {
  const d = new Date(ts)
  return d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
}

export default function App() {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: crypto.randomUUID?.() || Math.random().toString(36).slice(2),
      role: 'bot',
      text: "Hi! I'm your assistant. Ask me anything.",
      ts: Date.now()
    }
  ])
  const [input, setInput] = useState('')
  const [isTyping, setIsTyping] = useState(false)
  const scrollerRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    scrollerRef.current?.scrollTo({ top: scrollerRef.current.scrollHeight, behavior: 'smooth' })
  }, [messages, isTyping])

  async function handleSend(msg?: string) {
    const text = (msg ?? input).trim()
    if (!text) return
    setInput('')
    const userMsg: ChatMessage = {
      id: crypto.randomUUID?.() || Math.random().toString(36).slice(2),
      role: 'user',
      text,
      ts: Date.now()
    }
    setMessages(prev => [...prev, userMsg])
    setIsTyping(true)
    try {
      const resp: RasaResponseMessage[] = await sendToRasa(text)
      const mapped: ChatMessage[] = resp.map((r) => ({
        id: crypto.randomUUID?.() || Math.random().toString(36).slice(2),
        role: 'bot',
        text: r.text,
        image: r.image,
        buttons: r.buttons,
        ts: Date.now()
      }))
      if (mapped.length === 0) {
        mapped.push({
          id: crypto.randomUUID?.() || Math.random().toString(36).slice(2),
          role: 'bot',
          text: '…',
          ts: Date.now()
        })
      }
      setMessages(prev => [...prev, ...mapped])
    } catch (e: any) {
      setMessages(prev => [...prev, {
        id: crypto.randomUUID?.() || Math.random().toString(36).slice(2),
        role: 'bot',
        text: 'Could not reach Rasa: ' + (e?.message || String(e)),
        ts: Date.now()
      }])
    } finally {
      setIsTyping(false)
    }
  }

  function onButtonClick(payload: string) {
    handleSend(payload)
  }

  return (
    <div className="card">
      <header>
        <span className="dot" />
        <h1>Rasa React Chat</h1>
      </header>

      <div className="chat" ref={scrollerRef}>
        {messages.map(m => (
          <div key={m.id} className={m.role === 'bot' ? 'row bot' : 'row user'}>
            {m.role === 'bot' ? <BotAvatar/> : <UserAvatar/>}
            <div>
              <div className="bubble">
                {m.text && <div>{m.text}</div>}
                {m.image && <div style={{marginTop: 8}}><img src={m.image} alt="bot" style={{maxWidth: '320px', borderRadius: 10}} /></div>}
                {m.buttons && m.buttons.length > 0 && (
                  <div style={{display:'flex', gap: 8, marginTop: 10, flexWrap:'wrap'}}>
                    {m.buttons.map((b, i) => (
                      <button key={i} onClick={() => onButtonClick(b.payload)} style={{cursor:'pointer', padding:'8px 10px', borderRadius:8, border:'1px solid rgba(255,255,255,0.2)', background:'transparent', color:'inherit'}}>
                        {b.title}
                      </button>
                    ))}
                  </div>
                )}
              </div>
              <div className="meta">{formatTime(m.ts)}</div>
            </div>
          </div>
        ))}
        {isTyping && (
          <div className="row bot">
            <BotAvatar/>
            <div>
              <div className="bubble typing"><span className="dotty"><span></span><span></span><span></span></span></div>
            </div>
          </div>
        )}
      </div>

      <div className="composer">
        <input
          placeholder="Type a message…"
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => { if (e.key === 'Enter') handleSend() }}
        />
        <button onClick={() => handleSend()}>Send</button>
      </div>
      <div className="hint">
        <div className="links">
          REST endpoint expected at <code>/webhooks/rest/webhook</code>. Configure <code>VITE_RASA_BASE_URL</code> in <code>.env</code>.
        </div>
      </div>
    </div>
  )
}
