# 🌌 CosmosAI — Vikas Edition

An AI-powered astronomy learning assistant that teaches, mentors, and guides students through the cosmos.

**Created by Vikas** 🇮🇳

## Features

- 🎓 **Educator Mode** — Lesson plans, activities, worksheets
- 🔬 **Researcher Mode** — Literature summaries, methods, references
- ❓ **Quiz Mode** — Auto-generated quizzes with answers
- 📖 **Storyteller Mode** — Space narratives and planetarium scripts
- 🧭 **Mentor Mode** — Career guidance for aspiring astronomers
- 🌍 **Community Mode** — Citizen science projects and club setup

## Quick Start

### Backend

```bash
cd backend
cp .env.example .env          # Add your OpenAI API key
pip install -r requirements.txt
python main.py                 # Runs on port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev                    # Runs on port 3000
```

Open http://localhost:3000 and start exploring the universe! 🚀

## Tech Stack

- **Frontend:** React + Vite
- **Backend:** Python FastAPI
- **AI:** OpenAI API (configurable)
- **Styling:** Custom CSS with space theme

## Architecture

```
cosmos-ai/
├── backend/
│   ├── main.py           # FastAPI server with LLM integration
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.jsx       # Main chat interface
│   │   ├── components/   # Mode selector, etc.
│   │   └── styles/       # Space-themed CSS
│   ├── index.html
│   └── package.json
└── README.md
```

## License

MIT
