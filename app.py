"""FastAPI web service and interactive UI for the Identity Pattern Detector."""

import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

from core.models import DetectionRequest, DetectionResponse
from core.detector import IdentityPatternDetector
from core.patterns import IDENTITY_PATTERNS

app = FastAPI(
    title="Identity Pattern Detector",
    description="Privacy-first linguistic pattern and identity tether detection for executive coaching.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

detector = IdentityPatternDetector()


@app.get("/health")
def health_check():
    """Health check endpoint for Render."""
    return {
        "status": "healthy",
        "service": "identity-pattern-detector",
        "version": "1.0.0",
        "model": detector.model,
    }


@app.get("/api/patterns")
def list_patterns():
    """List all supported identity patterns in the taxonomy."""
    return {"patterns": IDENTITY_PATTERNS}


@app.post("/api/detect", response_model=DetectionResponse)
async def detect_patterns(request: DetectionRequest):
    """Detect unconscious identity patterns in reflection text."""
    if not request.text or len(request.text.strip()) < 5:
        raise HTTPException(status_code=400, detail="Text must be at least 5 characters.")
    return await detector.detect(request)


@app.get("/", response_class=HTMLResponse)
def index_page():
    """Interactive single-page application for testing pattern detection."""
    return HTMLResponse(content=HTML_CONTENT)


HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Identity Pattern Detector | Open-Source AI for Coaching</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');
    body { font-family: 'Plus Jakarta Sans', sans-serif; }
    code, pre { font-family: 'JetBrains Mono', monospace; }
  </style>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen flex flex-col selection:bg-indigo-500 selection:text-white">

  <!-- Header -->
  <header class="border-b border-slate-800/80 bg-slate-900/60 backdrop-blur sticky top-0 z-50">
    <div class="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="w-8 h-8 rounded-lg bg-gradient-to-tr from-indigo-500 to-purple-500 flex items-center justify-center font-bold text-white shadow-lg shadow-indigo-500/20">
          IP
        </div>
        <span class="font-bold text-lg tracking-tight bg-gradient-to-r from-white to-slate-400 bg-clip-text text-transparent">
          Identity Pattern Detector
        </span>
        <span class="text-xs px-2 py-0.5 rounded-full bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 font-medium">
          Open-Source
        </span>
      </div>
      <div class="flex items-center gap-4 text-sm">
        <a href="https://github.com/shawnmichaelGT/identity-pattern-detector" target="_blank" class="text-slate-400 hover:text-white transition flex items-center gap-1.5">
          <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"/></svg>
          GitHub
        </a>
        <a href="#about" class="text-slate-400 hover:text-white transition">About</a>
      </div>
    </div>
  </header>

  <!-- Hero & Explainer -->
  <main class="flex-1 max-w-6xl mx-auto px-6 py-10 w-full space-y-10">
    <div class="text-center max-w-3xl mx-auto space-y-3">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-slate-900 border border-slate-800 text-xs text-slate-300 mb-2">
        <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
        Built for Hacktoberfest 2026 • Hosted on Render
      </div>
      <h1 class="text-4xl sm:text-5xl font-extrabold tracking-tight text-white">
        Detect unconscious identity tethers before your next coaching call.
      </h1>
      <p class="text-slate-400 text-base sm:text-lg">
        Extract subtle patterns like <span class="text-indigo-400 font-medium">Shrinking</span>, <span class="text-purple-400 font-medium">Proving</span>, and <span class="text-pink-400 font-medium">Over-Functioning</span> from executive transcripts and client journals using open-weight AI.
      </p>
    </div>

    <!-- Interactive Analyzer Card -->
    <div class="bg-slate-900/50 border border-slate-800/80 rounded-2xl p-6 sm:p-8 backdrop-blur shadow-2xl">
      <div class="space-y-4">
        <!-- Sample Previews -->
        <div class="flex items-center justify-between flex-wrap gap-2">
          <label class="text-xs font-semibold text-slate-400 uppercase tracking-wider">
            Client Reflection or Transcript
          </label>
          <div class="flex items-center gap-1.5 flex-wrap">
            <span class="text-xs text-slate-500 mr-1">Load sample:</span>
            <button onclick="loadSample('shrinking')" class="text-xs px-2.5 py-1 rounded-md bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700/60 transition">
              Shrinking
            </button>
            <button onclick="loadSample('proving')" class="text-xs px-2.5 py-1 rounded-md bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700/60 transition">
              Proving
            </button>
            <button onclick="loadSample('overfunctioning')" class="text-xs px-2.5 py-1 rounded-md bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700/60 transition">
              Over-Functioning
            </button>
            <button onclick="loadSample('avoiding')" class="text-xs px-2.5 py-1 rounded-md bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700/60 transition">
              Avoiding
            </button>
            <button onclick="loadSample('owning')" class="text-xs px-2.5 py-1 rounded-md bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700/60 transition">
              Ownership
            </button>
          </div>
        </div>

        <textarea id="reflectionText" rows="5" class="w-full bg-slate-950 border border-slate-800 rounded-xl p-4 text-sm text-slate-200 placeholder-slate-600 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 focus:border-indigo-500/50 transition font-mono leading-relaxed" placeholder="Paste client reflection, evening check-in, or session transcript here..."></textarea>

        <div class="flex items-center justify-between pt-2">
          <div class="text-xs text-slate-500">
            Privacy: Runs in-memory. Zero data logged or retained.
          </div>
          <button id="analyzeBtn" onclick="runAnalysis()" class="px-6 py-2.5 rounded-xl bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white font-semibold text-sm shadow-lg shadow-indigo-500/25 transition flex items-center gap-2">
            <span>Analyze Linguistic Tethers</span>
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
          </button>
        </div>
      </div>

      <!-- Results Display Container -->
      <div id="resultsContainer" class="hidden mt-8 pt-8 border-t border-slate-800/80 space-y-6">
        <div class="flex items-center justify-between flex-wrap gap-4 bg-slate-950/60 p-4 rounded-xl border border-slate-800">
          <div>
            <div class="text-xs text-slate-500 font-medium">Primary Identity Pattern</div>
            <div id="primaryPattern" class="text-xl font-bold text-white mt-0.5">--</div>
          </div>
          <div>
            <div class="text-xs text-slate-500 font-medium">Friction Level</div>
            <div id="frictionBadge" class="mt-0.5 inline-block text-xs font-semibold px-2.5 py-0.5 rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">--</div>
          </div>
          <div>
            <div class="text-xs text-slate-500 font-medium">Runtime Engine</div>
            <div id="modelBadge" class="text-xs font-mono text-slate-400 mt-1">--</div>
          </div>
        </div>

        <div id="summaryBox" class="text-sm text-slate-300 bg-indigo-500/5 border border-indigo-500/20 rounded-xl p-4">
          <!-- Executive summary injected here -->
        </div>

        <!-- Pattern Cards List -->
        <div class="space-y-4">
          <h3 class="text-xs font-semibold text-slate-400 uppercase tracking-wider">Detected Patterns & Evidence</h3>
          <div id="patternCards" class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <!-- Pattern Cards dynamically inserted -->
          </div>
        </div>

        <!-- Coach Socratic Prompt Box -->
        <div id="coachingPromptBox" class="bg-gradient-to-r from-amber-500/10 to-orange-500/10 border border-amber-500/30 rounded-xl p-5">
          <div class="flex items-center gap-2 text-amber-400 text-xs font-bold uppercase tracking-wider mb-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
            Recommended Socratic Inquiry for Next Live Session
          </div>
          <div id="coachingQuestionText" class="text-base text-amber-200 font-medium italic">
            --
          </div>
        </div>
      </div>
    </div>

    <!-- Commercial CTA / Upstream Platform -->
    <div class="bg-gradient-to-r from-indigo-950/40 via-purple-950/20 to-slate-900 border border-indigo-500/20 rounded-2xl p-8 flex flex-col md:flex-row items-center justify-between gap-6">
      <div class="space-y-2">
        <div class="text-xs uppercase font-bold tracking-wider text-indigo-400">Upstream Platform</div>
        <h3 class="text-xl font-bold text-white">Powering the Identity Breakthrough Engine</h3>
        <p class="text-slate-400 text-sm max-w-xl">
          This detector is the open-source linguistic engine extracted from the <strong>Identity Breakthrough Engine</strong>—the multi-tenant SaaS that automates Socratic between-session reflections, longitudinal pattern tracking, and pre-session briefings for boutique coaching practices.
        </p>
      </div>
      <a href="https://github.com/shawnmichaelGT/identity-pattern-detector" target="_blank" class="px-5 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 font-semibold text-xs border border-slate-700 whitespace-nowrap transition">
        View Project on GitHub →
      </a>
    </div>
  </main>

  <footer class="border-t border-slate-800/80 bg-slate-950 py-6 text-center text-xs text-slate-500">
    Identity Pattern Detector • Open-Source under MIT License • Built for Hacktoberfest 2026
  </footer>

  <script>
    const SAMPLES = {
      shrinking: "Honestly, the executive committee praised our presentation, but I think I just got lucky with the questions they asked. It really wasn't a big deal. Anyone could have thrown those slides together if they had the raw data.",
      proving: "I had to stay up until 2am rewriting every single slide because they need to see that I'm fully on top of every metric. If I don't do it perfectly, they'll think I can't handle this VP seat. I can't afford to look weak in front of the board.",
      overfunctioning: "I had to step in and fix the team's project plan over the weekend. It's just faster if I do it myself. Nobody else was handling it, and I couldn't just let them fail even though it's exhausting me to carry everyone.",
      avoiding: "We probably need more data before having that tough conversation with Sarah about her missed deliverables. It's just not the right timing with end-of-quarter coming up, so I'm putting it on the backburner for now.",
      owning: "I take full responsibility for the missed project deadline. I chose to prioritize the architecture review over UI polish, and moving forward I will communicate that trade-off much earlier to the leadership team."
    };

    function loadSample(key) {
      document.getElementById('reflectionText').value = SAMPLES[key];
    }

    async function runAnalysis() {
      const text = document.getElementById('reflectionText').value.trim();
      if (!text) {
        alert("Please enter reflection text or click a sample button.");
        return;
      }

      const btn = document.getElementById('analyzeBtn');
      const originalText = btn.innerHTML;
      btn.innerHTML = `<span class="animate-spin inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full mr-2"></span> Analyzing...`;
      btn.disabled = true;

      try {
        const res = await fetch('/api/detect', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text: text })
        });
        if (!res.ok) throw new Error("Analysis failed");
        const data = await res.json();
        renderResults(data);
      } catch (err) {
        alert("Error analyzing text: " + err.message);
      } finally {
        btn.innerHTML = originalText;
        btn.disabled = false;
      }
    }

    function renderResults(data) {
      document.getElementById('resultsContainer').classList.remove('hidden');
      document.getElementById('primaryPattern').innerText = data.primary_pattern || "Grounded";
      document.getElementById('modelBadge').innerText = data.model_used;
      document.getElementById('summaryBox').innerText = data.executive_summary;

      const frictionBadge = document.getElementById('frictionBadge');
      frictionBadge.innerText = data.friction_level + " Friction";
      if (data.friction_level === 'High') {
        frictionBadge.className = "mt-0.5 inline-block text-xs font-semibold px-2.5 py-0.5 rounded-full bg-red-500/10 text-red-400 border border-red-500/20";
      } else if (data.friction_level === 'Moderate') {
        frictionBadge.className = "mt-0.5 inline-block text-xs font-semibold px-2.5 py-0.5 rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20";
      } else {
        frictionBadge.className = "mt-0.5 inline-block text-xs font-semibold px-2.5 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20";
      }

      const container = document.getElementById('patternCards');
      container.innerHTML = '';

      if (!data.patterns || data.patterns.length === 0) {
        container.innerHTML = `<div class="col-span-2 text-sm text-slate-400 italic">No acute identity patterns detected. Reflection appears clear and non-defensive.</div>`;
        document.getElementById('coachingPromptBox').classList.add('hidden');
        return;
      }

      data.patterns.forEach(pat => {
        const card = document.createElement('div');
        card.className = "bg-slate-950 border border-slate-800 rounded-xl p-4 space-y-3";
        let quotesHtml = '';
        if (pat.evidence && pat.evidence.length > 0) {
          quotesHtml = pat.evidence.map(e => `
            <div class="text-xs bg-slate-900 border border-slate-800/80 p-2.5 rounded-lg text-slate-300">
              <div class="italic font-mono text-indigo-300">"${e.quote}"</div>
              ${e.marker ? `<div class="text-[10px] text-slate-500 mt-1">Marker: <span class="text-purple-400">${e.marker}</span></div>` : ''}
              <div class="text-[11px] text-slate-400 mt-1">${e.explanation}</div>
            </div>
          `).join('');
        }

        card.innerHTML = `
          <div class="flex items-center justify-between">
            <div class="font-bold text-white text-base">${pat.pattern_name}</div>
            <div class="text-xs font-mono px-2 py-0.5 rounded bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
              ${Math.round(pat.confidence * 100)}% match
            </div>
          </div>
          <div class="text-xs text-slate-500">${pat.category}</div>
          <div class="space-y-2 pt-1">${quotesHtml}</div>
        `;
        container.appendChild(card);
      });

      const top = data.patterns[0];
      if (top && top.coaching_inquiry) {
        document.getElementById('coachingPromptBox').classList.remove('hidden');
        document.getElementById('coachingQuestionText').innerText = `"${top.coaching_inquiry}"`;
      } else {
        document.getElementById('coachingPromptBox').classList.add('hidden');
      }

      // Smooth scroll to results
      document.getElementById('resultsContainer').scrollIntoView({ behavior: 'smooth' });
    }

    // Preload shrinking on first load
    loadSample('shrinking');
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=int(os.getenv("PORT", 8080)), reload=True)
