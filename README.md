# Identity Pattern Detector 🧠🔍

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)
[![Hacktoberfest 2026](https://img.shields.io/badge/Hacktoberfest-2026-orange.svg)](https://dev.to/challenges/hacktoberfest-week2-2026-10-12)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)

An open-source linguistic pattern analyzer that detects unconscious identity tethers (**Shrinking**, **Proving**, **Over-Functioning**, **Avoiding**, **Defending**) from client reflections, journal entries, and session transcripts using open-weight AI.

Built for executive coaches, leadership facilitators, therapists, and reflective founders.

---

## 💡 The Problem It Solves

Most executive coaching clients pay \$1,500 to \$5,000/month for bi-weekly live calls. But between sessions, high achievers quietly drift back into conditioned identity patterns:
- **Shrinking** after major wins by attributing success to "luck."
- **Proving** their worth through 80-hour weeks to soothe imposter anxiety.
- **Over-Functioning** by rewriting team deliverables instead of holding direct reports accountable.

When the live session begins, the coach loses the first 20 minutes excavating what slipped.

**Identity Pattern Detector** runs between calls—either as an automated reflection analyzer or an offline transcript parser—to highlight exact linguistic tethers and generate targeted Socratic questions before the next coaching conversation.

---

## 🏛️ Identity Taxonomy & Linguistic Markers

| Pattern | Category | Core Belief | Sample Linguistic Markers |
| :--- | :--- | :--- | :--- |
| **Shrinking** | Diminishment | *"Staying small is safer than being exposed."* | `"just"`, `"got lucky"`, `"not a big deal"`, `"anyone could have"` |
| **Proving** | Over-Compensation | *"My worth is equal to my performance."* | `"had to prove"`, `"worked until 2am"`, `"can't afford to look weak"` |
| **Over-Functioning** | Boundary Collapse | *"If I don't carry this, everything falls apart."* | `"had to step in"`, `"faster if I do it myself"`, `"responsible for all"` |
| **Avoiding** | Deflection | *"Confronting this will cause irreversible friction."* | `"need more data"`, `"not the right timing"`, `"putting on backburner"` |
| **Defending** | Armor | *"Admitting a flaw will be weaponized against me."* | `"in my defense"`, `"they don't understand"`, `"wasn't my fault"` |
| **Grounded Ownership** | Aligned Presence | *"My worth is inherent; I can hold standards cleanly."* | `"I take responsibility for"`, `"I decided to"`, `"clear boundary"` |

---

## 🚀 Quickstart

### 1. Clone & Install

```bash
git clone https://github.com/shawnmichaelGT/identity-pattern-detector.git
cd identity-pattern-detector
pip install -r requirements.txt
```

### 2. Terminal CLI

Run instant analysis with rich formatting:

```bash
# Test with a built-in sample
python cli.py --sample shrinking

# Analyze a direct string
python cli.py "Honestly, I think I just got lucky with the board presentation. It wasn't really a big deal."

# Analyze a transcript file
python cli.py --file examples/reflection.txt
```

### 3. Interactive Web UI

Launch the local FastAPI service and open the browser interface:

```bash
python app.py
```

Visit `http://localhost:8080` to paste transcripts, test preset archetypes, and review detected quotes, confidence scores, and coaching prompts.

---

## 🛡️ Why Open-Source & Open-Weight AI?

1. **Client Confidentiality:** Coaching reflections are some of the most private text a person writes. Out of the box, the detector sends text to OpenRouter, a third-party API, so OpenRouter's data policy applies. To keep text on infrastructure you control, point `OPEN_AI_API_BASE` at a self-hosted OpenAI-compatible endpoint (for example Ollama at `http://localhost:11434/v1` or vLLM serving **Qwen 2.5**, **Hermes 3** or **Llama 3.2**) and set `OPEN_AI_API_KEY` to any non-empty value. Or leave the key unset and use the offline rule engine below, which sends nothing anywhere.
2. **Cost:** The default model is a 7B open-weight model, which is inexpensive to call through a gateway. Self-hosting replaces per-token billing with a fixed server cost.
3. **Deterministic Fallback Engine:** If no LLM endpoint or API key is configured, the detector automatically falls back to an offline heuristic rule engine, ensuring tests and local development work reliably out of the box.

---

## ☁️ Deploying to Render

This project includes a native `render.yaml` blueprint for 1-click deployment on Render:

1. Fork this repository to your GitHub account.
2. In the [Render Dashboard](https://dashboard.render.com/), click **New** → **Blueprint**.
3. Select your repository. Render will automatically configure the Python service with `/health` monitoring.
4. (Optional) Set your `OPEN_AI_API_KEY` environment variable in Render if using an external open-weight inference gateway (OpenRouter, Together, HuggingFace Inference Endpoints).

---

## 🔗 The Commercial Upstream Engine

This micro-tool is an open-source extraction of the **Identity Breakthrough Engine (IBE)**—a full multi-tenant between-session SaaS for professional coaching practices that provides:
- Conversational reflection agents over SMS, WhatsApp and the web
- Longitudinal pattern tracking across weeks of client journals
- Auto-generated 1-page pre-session briefing PDFs for coaches
- Custom methodology schema injection (Identity-Driven Leadership™, R.E.A.L. Mastery™)

The full engine is a private commercial product. Learn more at [getidentitydriven.com](https://getidentitydriven.com).

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
