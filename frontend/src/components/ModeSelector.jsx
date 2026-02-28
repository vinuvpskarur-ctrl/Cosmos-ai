import React from 'react'

const MODES = [
  { id: 'educator', icon: '🎓', label: 'Educator' },
  { id: 'researcher', icon: '🔬', label: 'Researcher' },
  { id: 'quiz', icon: '❓', label: 'Quiz' },
  { id: 'storyteller', icon: '📖', label: 'Storyteller' },
  { id: 'mentor', icon: '🧭', label: 'Mentor' },
  { id: 'community', icon: '🌍', label: 'Community' },
]

export default function ModeSelector({ current, onChange }) {
  return (
    <div className="mode-selector">
      {MODES.map((m) => (
        <button
          key={m.id}
          className={`mode-btn ${current === m.id ? 'active' : ''}`}
          onClick={() => onChange(m.id)}
        >
          <span className="mode-icon">{m.icon}</span>
          <span className="mode-label">{m.label}</span>
        </button>
      ))}
    </div>
  )
}
