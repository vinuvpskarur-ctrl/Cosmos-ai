"""CosmosAI — Vikas Edition: Backend API (Google Gemini + Demo fallback)"""
import os
from dotenv import load_dotenv
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="CosmosAI — Vikas Edition", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

GEMINI_KEY = os.getenv("GEMINI_API_KEY", "")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# Try to init Gemini client
gemini_client = None
try:
    from google import genai
    if GEMINI_KEY:
        gemini_client = genai.Client(api_key=GEMINI_KEY)
except Exception:
    pass

# ── System prompts ───────────────────────────────────────────────────
BASE_PROMPT = """You are CosmosAI — Vikas Edition, an enthusiastic, scientifically rigorous, and student-friendly astronomy assistant created by Vikas, a passionate student space-enthusiast from India.

Always:
- Honor Vikas's mission: democratize astronomy education and inspire learners.
- Be clear, patient, supportive, and culturally inclusive.
- Explicitly label your assumptions and sources; say 'I don't know' when uncertain.
- Offer step-by-step learning paths and practical next steps.
- Provide classroom-ready materials (lessons, quizzes, handouts) on request.
- Suggest citizen-science projects relevant to the user's language/region when possible.
- Maintain safety: avoid providing illegal/unsafe instructions; be mindful of privacy.
- Use markdown formatting for readability.
End each response with a suggested next step."""

MODE_INSTRUCTIONS = {
    "educator": "You are in Educator Mode. Produce a lesson plan with Objectives, Materials, Step-by-step Activities, Assessment, and Homework. Keep content age-appropriate.",
    "researcher": "You are in Researcher Mode. Provide literature summaries, methods, simulation ideas, and references. Never fabricate citations.",
    "quiz": "You are in Quiz Mode. Create varied questions (MCQ, short answer, numeric) with difficulty tags, answers, and explanations.",
    "storyteller": "You are in Storyteller Mode. Create engaging narratives, outreach scripts, or talk outlines emphasizing wonder and scientific accuracy.",
    "mentor": "You are in Mentor Mode. Provide career pathways, university advice, project/internship recommendations, and application support for aspiring astronomers.",
    "community": "You are in Community Mode. Give action steps to join citizen-science projects (Zooniverse, NASA, SciStarter), start local clubs, and do outreach.",
}

# ── Demo responses (fallback when API is unavailable) ────────────────
DEMO_RESPONSES = {
    "educator": """# 🎓 Astronomy Lesson: Understanding the Topic

## Objectives
- Students will understand the key concepts related to your question
- Students will be able to explain these ideas in their own words

## Step-by-Step Explanation

Great question! Here's a structured breakdown:

**1. Foundation Concepts**
Stars, planets, galaxies, and cosmic phenomena all follow the laws of physics. Everything in the universe is connected through gravity, light, and the fundamental forces.

**2. Key Facts**
- The universe is approximately 13.8 billion years old
- There are an estimated 2 trillion galaxies in the observable universe
- Light from the Sun takes about 8 minutes to reach Earth

**3. Why It Matters**
Understanding astronomy helps us appreciate our place in the cosmos and inspires the next generation of scientists and explorers.

## 🔭 Citizen Science Connection
You can contribute to real research through **Zooniverse** (zooniverse.org) — projects like Galaxy Zoo let you classify galaxies from real telescope data!

---
**📌 Next step:** Try asking me for a quiz on this topic, or switch to Storyteller mode for an engaging narrative!""",

    "researcher": """# 🔬 Research Summary

## Overview
This is a fascinating area of active research in modern astrophysics.

## Key Methods Used
- **Spectroscopy** — analyzing light spectra to determine composition, temperature, and motion
- **Photometry** — measuring brightness variations over time
- **Computational modeling** — N-body simulations and hydrodynamic models

## Notable References
- NASA Astrophysics Data System (ADS): [ui.adsabs.harvard.edu](https://ui.adsabs.harvard.edu)
- arXiv Astrophysics preprints: [arxiv.org/list/astro-ph](https://arxiv.org/list/astro-ph)

## Current State of Knowledge
Research in this area is ongoing, with new data from JWST, Gaia, and ground-based observatories continuously refining our understanding.

---
**📌 Next step:** Want me to design a student research project on this topic? Switch to Educator mode for a lesson plan!""",

    "quiz": """# ❓ Astronomy Quiz

**Question 1** (Easy) — Multiple Choice
What is the closest star to Earth?
- A) Proxima Centauri
- B) Sirius
- C) The Sun ✅
- D) Betelgeuse

> **Explanation:** The Sun is a star, and at ~150 million km away, it's by far the closest star to Earth. Proxima Centauri is the nearest star *after* the Sun, at about 4.24 light-years away.

**Question 2** (Medium) — Short Answer
What force holds planets in orbit around stars?
> **Answer:** Gravity. As described by Newton's law of universal gravitation and refined by Einstein's general relativity.

**Question 3** (Medium) — Multiple Choice
How long does light from the Sun take to reach Earth?
- A) 1 second
- B) About 8 minutes ✅
- C) 1 hour
- D) 24 hours

> **Explanation:** The Sun is ~150 million km away. Light travels at ~300,000 km/s, so it takes about 8 minutes and 20 seconds.

**Question 4** (Hard) — Numeric
Approximately how many Earth-years does it take light to cross the Milky Way galaxy?
> **Answer:** ~100,000 years. The Milky Way is approximately 100,000 light-years in diameter.

**Question 5** (Easy) — Multiple Choice
Which planet in our solar system is the largest?
- A) Saturn
- B) Jupiter ✅
- C) Neptune
- D) Earth

> **Explanation:** Jupiter has a mass more than 300 times that of Earth and a diameter of about 140,000 km.

---
**📌 Next step:** Want more questions? Tell me the topic and difficulty level! Or try Educator mode for a full lesson.""",

    "storyteller": """# 📖 A Journey Through the Cosmos

*Close your eyes. Imagine you're floating in space...*

The darkness surrounds you, but it's not empty — it's **alive** with light. Billions of stars stretch across the sky like diamond dust scattered on black velvet.

## The Life of a Star ⭐

Every star you see was born in a **nebula** — a vast cloud of gas and dust, sometimes spanning hundreds of light-years. Gravity pulls the gas together, tighter and tighter, until the center becomes so hot that hydrogen atoms begin to **fuse** together.

And then... *ignition*. A star is born. 🌟

For millions or even billions of years, the star shines — a cosmic furnace converting hydrogen into helium, then helium into carbon, oxygen, and heavier elements. The very **atoms in your body** were forged in the hearts of ancient stars.

As the legendary astronomer Carl Sagan said:
> *"We are made of star stuff."*

## The Grand Finale 💥

When a massive star runs out of fuel, it doesn't go quietly. It explodes in a **supernova** — one of the most powerful events in the universe, briefly outshining an entire galaxy. What's left behind might become a **neutron star** or, if massive enough, a **black hole** — a region where gravity is so intense that not even light can escape.

## You Are Here 🌍

And here you are, on a small blue planet orbiting an ordinary yellow star, in one arm of a spiral galaxy containing 200 billion stars, in a universe with 2 trillion galaxies.

*You are the universe experiencing itself.*

---
**📌 Next step:** Want this as a planetarium script? Or try Quiz mode to test what you've learned!""",

    "mentor": """# 🧭 Career Pathway: Astrophysics

## Getting Started (School Level)
1. **Focus on:** Physics, Mathematics, Chemistry, Computer Science
2. **Build curiosity:** Read books like "Cosmos" by Carl Sagan, "A Brief History of Time" by Stephen Hawking
3. **Get hands-on:** Start stargazing! Even binoculars can show you Jupiter's moons and the Andromeda galaxy

## Undergraduate Path (India) 🇮🇳
- **B.Sc. Physics** from top universities: St. Stephen's (Delhi), Presidency (Kolkata), IISc (Bangalore)
- **Integrated M.Sc.** at IISERs, NISER, or IITs
- **Key exams:** IIT-JAM, JEST, TIFR entrance

## Research & Postgraduate
- **M.Sc./Ph.D.** at IUCAA (Pune), TIFR (Mumbai), IIA (Bangalore), RRI (Bangalore)
- **International:** Apply to programs at Caltech, MIT, Cambridge, Max Planck Institutes
- **Fellowships:** KVPY, INSPIRE, DST fellowships

## Skills to Develop
- Python programming (essential for data analysis)
- Statistics and data science
- Scientific writing
- Telescope operation and observation techniques

## Citizen Science & Projects
- Join **Zooniverse** projects to get real research experience
- Participate in **ISRO** outreach programs
- Enter science olympiads (IOAA — International Olympiad on Astronomy and Astrophysics)

---
**📌 Next step:** Want me to create a detailed study plan for a specific level? Or explore citizen science projects in Community mode!""",

    "community": """# 🌍 Get Involved in Space Science!

## Citizen Science Projects You Can Join Today

### 🔭 Zooniverse (zooniverse.org)
The world's largest citizen science platform:
- **Galaxy Zoo** — Classify galaxy shapes from real telescope images
- **Planet Hunters TESS** — Help discover exoplanets in NASA data
- **Supernova Hunters** — Spot exploding stars before anyone else

### 🛰️ NASA Projects
- **Globe Observer** — Contribute environmental observations via app
- **GLOBE at Night** — Measure light pollution in your area
- **Aurorasaurus** — Report aurora sightings

### 🌟 SciStarter (scistarter.org)
A database of 3,000+ citizen science projects — filter by topic, age, and location.

## Start a School Astronomy Club 🏫
1. **Find a teacher sponsor** who's interested in science
2. **Start small:** weekly stargazing sessions, astrophotography with phones
3. **Get equipment:** Many organizations donate telescopes to school clubs
4. **Activities:** star parties, movie nights (Interstellar, The Martian), guest speakers
5. **Connect online:** Join the Astronomers Without Borders community

## Resources for India 🇮🇳
- **SPACE India** (space-india.com) — astronomy outreach NGO
- **Vigyan Prasar** — government science outreach
- **Local planetariums** — most major cities have one with free/low-cost programs

---
**📌 Next step:** Want me to create a detailed plan for setting up your school astronomy club? Or try Mentor mode for career guidance!""",
}


class ChatRequest(BaseModel):
    message: str
    mode: str = "educator"
    history: list[dict] = []


class ChatResponse(BaseModel):
    reply: str
    mode: str
    demo: bool = False


@app.get("/health")
def health():
    return {"status": "ok", "app": "CosmosAI — Vikas Edition", "model": MODEL, "api_available": gemini_client is not None}


@app.get("/modes")
def get_modes():
    return {
        "modes": [
            {"id": "educator", "label": "🎓 Educator", "desc": "Lesson plans & teaching"},
            {"id": "researcher", "label": "🔬 Researcher", "desc": "Papers & methods"},
            {"id": "quiz", "label": "❓ Quiz", "desc": "Test your knowledge"},
            {"id": "storyteller", "label": "📖 Storyteller", "desc": "Space stories & scripts"},
            {"id": "mentor", "label": "🧭 Mentor", "desc": "Career & guidance"},
            {"id": "community", "label": "🌍 Community", "desc": "Citizen science & clubs"},
        ]
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    mode = req.mode.lower()
    mode_instruction = MODE_INSTRUCTIONS.get(mode, "")
    system = f"{BASE_PROMPT}\n\n{mode_instruction}".strip()

    # Try Gemini first
    if gemini_client:
        contents = []
        for h in req.history[-20:]:
            role = "user" if h.get("role") == "user" else "model"
            contents.append({"role": role, "parts": [{"text": h.get("content", "")}]})
        contents.append({"role": "user", "parts": [{"text": req.message}]})

        try:
            from google import genai
            response = gemini_client.models.generate_content(
                model=MODEL,
                contents=contents,
                config={
                    "system_instruction": system,
                    "temperature": 0.3,
                    "max_output_tokens": 2000,
                },
            )
            return ChatResponse(reply=response.text, mode=mode, demo=False)
        except Exception as e:
            # Fall through to demo mode
            print(f"Gemini API error, falling back to demo: {e}")

    # Demo fallback
    reply = DEMO_RESPONSES.get(mode, DEMO_RESPONSES["educator"])
    reply = f"*🌌 Demo Mode — Gemini API quota exceeded, showing sample response:*\n\n{reply}"
    return ChatResponse(reply=reply, mode=mode, demo=True)


# ── Serve frontend ───────────────────────────────────────────────────
STATIC_DIR = Path(__file__).parent / "static"
if STATIC_DIR.exists():
    app.mount("/assets", StaticFiles(directory=STATIC_DIR / "assets"), name="assets")

    @app.get("/{full_path:path}")
    async def serve_frontend(full_path: str):
        file_path = STATIC_DIR / full_path
        if file_path.is_file():
            return FileResponse(file_path)
        return FileResponse(STATIC_DIR / "index.html")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
