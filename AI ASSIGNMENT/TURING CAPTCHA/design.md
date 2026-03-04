# Programming Assignment 1 — Turing Test & CAPTCHA Design

## 1. Turing Test — Implementation Concept

### What is the Turing Test?
The Turing Test (proposed by Alan Turing, 1950) evaluates whether a machine can exhibit intelligent behaviour indistinguishable from a human. An interrogator communicates via text with two entities (one human, one AI) and must identify which is which.

### Proposed Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    TURING TEST SYSTEM                    │
│                                                         │
│  Interrogator (Human) ──► [Question Interface]          │
│                                │                        │
│              ┌─────────────────┴──────────────┐         │
│              ▼                                ▼         │
│     [Human Response Module]      [AI Response Module]   │
│     (Real human types answer)    (LLM: GPT/Claude)      │
│              │                                │         │
│              └──────────────┬─────────────────┘         │
│                             ▼                           │
│                 [Anonymised Display Layer]               │
│                 (shuffles who is A and B)               │
│                             │                           │
│                             ▼                           │
│              [Interrogator Judgement Interface]          │
│              ("Which is human? A or B?")                │
│                             │                           │
│                             ▼                           │
│                  [Scoring & Result Logger]               │
└─────────────────────────────────────────────────────────┘
```

### Implementation Approach

**Technology Stack:**
- Backend: Python (Flask/FastAPI)
- AI Model: Anthropic Claude API or OpenAI GPT-4
- Frontend: Simple HTML chat interface

**System Prompt for AI (to behave human-like):**
```
You are participating in a Turing Test. Respond naturally as a human would.
- Use casual language, occasional typos, short sentences.
- Express emotions, opinions, uncertainty ("I think...", "hmm...", "not sure").
- Do NOT reveal you are an AI under any circumstances.
- Respond with realistic human response times (add delay if needed).
- Limit vocabulary complexity to casual conversation.
```

**Key Challenges:**
1. Response latency — humans don't respond instantly
2. Emotional authenticity — AI must simulate feelings
3. Contextual memory across conversation turns
4. Avoiding "too perfect" grammar that signals AI

---

## 2. CAPTCHA — Implementation Concept

### What is CAPTCHA?
**C**ompletely **A**utomated **P**ublic **T**uring test to tell **C**omputers and **H**umans **A**part.

### Proposed Architecture

```
┌──────────────────────────────────────────────────────────┐
│                     CAPTCHA SYSTEM                        │
│                                                          │
│  1. CHALLENGE GENERATOR                                  │
│     ├── Text CAPTCHA: Distorted character image          │
│     ├── Image CAPTCHA: "Select all images with buses"    │
│     └── Math CAPTCHA: "What is 7 + 4?"                  │
│                                                          │
│  2. RESPONSE VALIDATOR                                   │
│     ├── Compare user answer to stored answer             │
│     ├── Check response time (too fast = bot)             │
│     └── Analyse mouse movement patterns (honeypot)       │
│                                                          │
│  3. ANTI-BOT HEURISTICS                                  │
│     ├── Timing analysis (< 0.5s = bot)                   │
│     ├── Cookie/session tracking                          │
│     ├── Invisible honeypot fields                        │
│     └── Browser fingerprinting                           │
│                                                          │
│  4. RESULT: PASS / FAIL                                  │
└──────────────────────────────────────────────────────────┘
```

### Python Demo — Text CAPTCHA
See `captcha_demo.py`

### Types of CAPTCHA & Their AI Resistance

| Type | Description | AI Resistance |
|---|---|---|
| Text (distorted) | OCR of noisy characters | Medium (modern OCR can crack) |
| Image recognition | "Select all traffic lights" | High (requires visual reasoning) |
| Audio CAPTCHA | Spoken digits/letters | Medium |
| Math CAPTCHA | Simple arithmetic | Low (easily scripted) |
| Behaviour-based | Mouse movement, keystroke patterns | High |
| reCAPTCHA v3 | Invisible; risk score from behaviour | Very High |

### Relationship to Turing Test

CAPTCHA is an **inverted Turing Test**:
- Turing Test: Human judges if response is human or AI.
- CAPTCHA: **Computer** judges if responder is human or AI.

Both measure the boundary between human and artificial intelligence.
