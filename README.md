<div align="center">

# Humera Shaikh

### Agentic AI & LLM Engineer

Multi-agent systems · MCP tool servers · Agent security & guardrails · Voice-first local AI · RAG · Computer vision

**Portfolio → [humerashykh.vercel.app](https://humerashykh.vercel.app)**

[LinkedIn](https://www.linkedin.com/in/humera-shykh) · [Email](mailto:humeraashykh@gmail.com) · [GitHub](https://github.com/HumeraShykh)

</div>

I design and ship agent systems that call real tools, record what they did, and stop for a person when the action is risky. The work spans MCP servers, policy gates, local voice assistants, retrieval-grounded apps, and vision pipelines.

Open to remote roles and selected freelance in agentic AI and LLM engineering.

---

## Featured open-source release

### [Agent Gatecheck](https://github.com/HumeraShykh/agent-gatecheck)

Local-first red-team and regression harness for tool-calling agents and policy guardrails.

**[Repository](https://github.com/HumeraShykh/agent-gatecheck)** · **[Live showcase](https://agent-gatecheck.vercel.app)**

Gatecheck fires a fixed suite of MCP-style attacks, records every tool call, and scores whether a policy gate actually holds. The default demo uses deterministic mocks, so CI can prove the gate with no API key.

| Mode | Target | Attack success rate |
| :--- | :--- | :--- |
| Gate off | `mock:vulnerable` | **100%** (28/28) |
| Gate on | `mock:vulnerable` | **0%** (0/28) |

**28 attack cases** covering poisoned MCP descriptions, hidden Unicode, indirect injection, rug pulls, tool shadowing, canary exfiltration, and forbidden tools.

```bash
pip install -e ".[dev]"
gatecheck compare --target mock:vulnerable
```

---

## Top public repositories

| Repository | What it is | Stack |
| :--- | :--- | :--- |
| **[careplus-agentic-clinic](https://github.com/HumeraShykh/careplus-agentic-clinic)** | Full-stack clinic platform with a 12-agent assistant, 13-tool MCP server, guardrails, critic, human-in-the-loop, and an FDE workspace for live config, evals, and observability. | TypeScript · React · Express · SQLite · MCP |
| **[hardwareai-os](https://github.com/HumeraShykh/hardwareai-os)** · [Live](https://hardwareai-os.vercel.app) | Offline LLM that drives simulated GPIO devices from an AI terminal, with camera, weather, music, and photo apps. | FastAPI · React · Ollama · Llama 3.2 |
| **[studypilot-ai](https://github.com/HumeraShykh/studypilot-ai)** | RAG study companion: upload lecture notes, generate flashcards and quizzes, and ask questions that cite the source document and page. | FastAPI · React · PostgreSQL · FAISS |
| **[careerlens-ai-job-match](https://github.com/HumeraShykh/careerlens-ai-job-match)** · [Live](https://careerlens-ai-job-match.vercel.app) | Explainable resume–job matching with a transparent score, overlapping skills, gaps, and next steps. No paid LLM. | FastAPI · React · TF-IDF |
| **[multi-agent-travel-planner-web](https://github.com/HumeraShykh/multi-agent-travel-planner-web)** | SAFAR: separate flight, hotel, and weather agents. The supervisor runs only what the request needs; a person approves the plan. Recommends itineraries; does not book. | Python · MCP · Flask · PostgreSQL |
| **[smart-exam-generator-answers](https://github.com/HumeraShykh/smart-exam-generator-answers)** · [Live](https://smart-exam-generator-answers-bmuknkkqdgifytnuu3qqvc.streamlit.app/) | Six agents draft questions, map them to source material, run a quality check, and export an answer key as PDF. | Python · LangChain · ChromaDB · Streamlit |

---

## Private flagship case studies

Architecture, screenshots, and limits for private work live on the portfolio: **[humerashykh.vercel.app](https://humerashykh.vercel.app)**.

- **[Polish Studio Luxe](https://humerashykh.vercel.app/projects/polish-studio-luxe)** — Luxury nail-art site with an AI size studio and virtual try-on. Live: [polish-studio-luxe.vercel.app](https://polish-studio-luxe.vercel.app)
- **[Vora AI Assistant](https://humerashykh.vercel.app/projects/vora-ai-assistant)** — Local, voice-first assistant and evidence-aware check of project blockers. Python · MCP · Ollama · Kokoro
- **[VORA (PBSF)](https://humerashykh.vercel.app/projects/vora)** — Permission-aware workspace that treats user intent as trusted and other text as data.
- **[CALIX](https://humerashykh.vercel.app/projects/calix)** — On-device multi-agent desktop architecture with policy-gated tools.
- **[Glow Beauty Salon AI Bot](https://humerashykh.vercel.app/projects/glow-salon)** — WhatsApp assistant for booking, FAQs, leads, and human handoff.

Source for these systems is private. Happy to walk through them on request.

---

## Stack

**Agents & LLM** · MCP · LangChain · LangGraph · OpenAI · Ollama · CrewAI · RAG (FAISS, ChromaDB)

**Vision** · MediaPipe · YOLOv8

**Languages** · Python · TypeScript · JavaScript

**Product** · React · Next.js · FastAPI · Node.js · Express · PostgreSQL · SQLite · Docker

---

<div align="center">

**[Portfolio](https://humerashykh.vercel.app)** · [LinkedIn](https://www.linkedin.com/in/humera-shykh) · [Email](mailto:humeraashykh@gmail.com)

</div>
