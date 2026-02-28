import React, { useState, useRef, useEffect } from 'react'
import ReactMarkdown from 'react-markdown'
import ModeSelector from './components/ModeSelector'
import './styles/app.css'

const QUICK_PROMPTS = [
  "Explain how stars are born",
  "Create a quiz on the solar system",
  "Tell me a story about black holes",
  "How can I start stargazing?",
  "What citizen science projects can I join?",
  "Career path in astrophysics in India",
]

const API_BASE = '/api'

export default function App() {
  const [mode, setMode] = useState('educator')
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const chatEndRef = useRef(null)
  const inputRef = useRef(null)

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const sendMessage = async (text) => {
    if (!text.trim()) return
    const userMsg = { role: 'user', content: text.trim() }
    const newMessages = [...messages, userMsg]
    setMessages(newMessages)
    setInput('')
    setLoading(true)

    try {
      const res = await fetch(`${API_BASE}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: text.trim(),
          mode,
          history: newMessages.slice(-20),
        }),
      })
      if (!res.ok) throw new Error(`Server error: ${res.status}`)
      const data = await res.json()
      setMessages([...newMessages, { role: 'assistant', content: data.reply }])
    } catch (err) {
      setMessages([...newMessages, {
        role: 'assistant',
        content: `⚠️ Connection error: ${err.message}\n\nMake sure the backend is running on port 8000 with a valid API key.`
      }])
    }
    setLoading(false)
    inputRef.current?.focus()
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    sendMessage(input)
  }

  const clearChat = () => setMessages([])

  return (
    <div className="app-layout">
      {/* Sidebar */}
      <aside className={`sidebar ${sidebarOpen ? 'open' : 'closed'}`}>
        <div className="sidebar-header">
          <div className="logo">
            <span className="logo-icon">🌌</span>
            <div>
              <h1 className="logo-title">CosmosAI</h1>
              <span className="logo-subtitle">Vikas Edition</span>
            </div>
          </div>
          <button className="sidebar-toggle" onClick={() => setSidebarOpen(!sidebarOpen)}>
            {sidebarOpen ? '◀' : '▶'}
          </button>
        </div>

        {sidebarOpen && (
          <>
            <div className="sidebar-section">
              <h3 className="section-label">Mode</h3>
              <ModeSelector current={mode} onChange={setMode} />
            </div>

            <div className="sidebar-section">
              <h3 className="section-label">Quick Prompts</h3>
              <div className="quick-prompts">
                {QUICK_PROMPTS.map((p, i) => (
                  <button key={i} className="quick-prompt" onClick={() => sendMessage(p)}>
                    {p}
                  </button>
                ))}
              </div>
            </div>

            <div className="sidebar-footer">
              <button className="clear-btn" onClick={clearChat}>🗑 Clear Chat</button>
              <p className="credit">Created by Vikas 🇮🇳</p>
            </div>
          </>
        )}
      </aside>

      {/* Main Chat */}
      <main className="chat-area">
        <div className="chat-messages">
          {messages.length === 0 && (
            <div className="welcome">
              <div className="welcome-icon">🔭</div>
              <h2>Welcome to CosmosAI</h2>
              <p>Your intelligent astronomy learning assistant. Ask me anything about space, stars, planets, galaxies, and beyond!</p>
              <div className="welcome-modes">
                <span>🎓 Learn</span>
                <span>🔬 Research</span>
                <span>❓ Quiz</span>
                <span>📖 Stories</span>
                <span>🧭 Mentor</span>
                <span>🌍 Community</span>
              </div>
            </div>
          )}

          {messages.map((msg, i) => (
            <div key={i} className={`message ${msg.role}`}>
              <div className="message-avatar">
                {msg.role === 'user' ? '👤' : '🌌'}
              </div>
              <div className="message-content">
                {msg.role === 'assistant' ? (
                  <ReactMarkdown>{msg.content}</ReactMarkdown>
                ) : (
                  <p>{msg.content}</p>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="message assistant">
              <div className="message-avatar">🌌</div>
              <div className="message-content">
                <div className="typing">
                  <span></span><span></span><span></span>
                </div>
              </div>
            </div>
          )}
          <div ref={chatEndRef} />
        </div>

        <form className="chat-input-form" onSubmit={handleSubmit}>
          <div className="input-wrapper">
            <input
              ref={inputRef}
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask about stars, planets, galaxies, black holes..."
              disabled={loading}
              autoFocus
            />
            <button type="submit" disabled={loading || !input.trim()} className="send-btn">
              {loading ? '⏳' : '🚀'}
            </button>
          </div>
          <p className="input-hint">
            Mode: <strong>{mode.charAt(0).toUpperCase() + mode.slice(1)}</strong> • Powered by AI • Built by Vikas
          </p>
        </form>
      </main>
    </div>
  )
}
