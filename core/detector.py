"""Identity pattern detector using open-weight models with heuristic fallback."""

import os
import re
import json
import logging
from typing import Optional, List, Dict, Any
import httpx

from .models import DetectionRequest, DetectionResponse, PatternMatch, LinguisticEvidence
from .patterns import IDENTITY_PATTERNS

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are an expert cognitive behavioral and identity pattern analyst for executive coaches.
Analyze the provided client transcript or reflection text. Detect unconscious identity patterns and linguistic tethers:
- Shrinking: Minimizing wins, self-effacing qualifiers ("just", "got lucky", "didn't really do much"), staying small.
- Proving: Hyper-credentialing, exhaustion to validate worth ("had to prove", "working until 2am", "can't afford to look weak").
- Over-functioning: Absorbing others' work/emotions, micromanagement as anxiety relief ("had to step in", "faster if I do it myself").
- Avoiding: Postponing discomfort, endless planning instead of action, intellectualizing feelings ("need more data", "not the right timing").
- Defending: Preemptive justification, hearing neutral feedback as attack ("in my defense", "they don't understand", "not my fault").
- Grounded Ownership: Authentic self-trust, clean accountability without self-flagellation or blame ("I take responsibility", "I decided to").

You must return valid JSON strictly conforming to this schema:
{
  "primary_pattern": "shrinking | proving | over_functioning | avoiding | defending | owning | none",
  "friction_level": "Low | Moderate | High",
  "executive_summary": "1-2 sentence executive briefing on the client's internal identity tension.",
  "patterns": [
    {
      "pattern_id": "shrinking",
      "pattern_name": "Shrinking",
      "category": "Diminishment",
      "confidence": 0.85,
      "evidence": [
        {
          "quote": "I guess I just got lucky with that deck.",
          "marker": "just / got lucky",
          "explanation": "Dismissing personal competence and attributing success entirely to chance."
        }
      ],
      "coaching_inquiry": "What becomes possible if you let that accomplishment stand without shrinking it?"
    }
  ]
}
Do NOT include preamble, markdown backticks, or commentary. Only return raw JSON.
"""


class IdentityPatternDetector:
    def __init__(
        self,
        api_base: Optional[str] = None,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
    ):
        self.api_base = api_base or os.getenv("OPEN_AI_API_BASE", "https://openrouter.ai/api/v1")
        self.api_key = api_key or os.getenv("OPEN_AI_API_KEY", "")
        # Default open-weight model: Qwen 2.5 7B or Hermes 3
        self.model = model or os.getenv("OPEN_AI_MODEL", "qwen/qwen-2.5-7b-instruct")

    async def detect(self, request: DetectionRequest) -> DetectionResponse:
        """Run pattern detection via open-weight LLM, falling back to heuristic engine if unavailable."""
        if self.api_key:
            try:
                return await self._detect_via_llm(request)
            except Exception as e:
                logger.warning(f"LLM detection failed or timed out: {e}. Falling back to heuristic analyzer.")

        return self._detect_via_heuristics(request)

    async def _detect_via_llm(self, request: DetectionRequest) -> DetectionResponse:
        user_prompt = f"Analyze this reflection:\n\n{request.text}"
        if request.context:
            user_prompt += f"\n\nContext: {request.context}"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/shawnmichaelGT/identity-pattern-detector",
            "X-Title": "Identity Pattern Detector",
        }

        payload = {
            "model": request.model or self.model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.1,
            "response_format": {"type": "json_object"} if "qwen" in self.model.lower() or "gpt" in self.model.lower() else None,
        }

        async with httpx.AsyncClient(timeout=25.0) as client:
            resp = await client.post(
                f"{self.api_base.rstrip('/')}/chat/completions",
                headers=headers,
                json=payload,
            )
            resp.raise_for_status()
            data = resp.json()
            raw_content = data["choices"][0]["message"]["content"].strip()

            # Clean markdown code block wraps if present
            if raw_content.startswith("```"):
                raw_content = re.sub(r"^```(?:json)?\s*", "", raw_content)
                raw_content = re.sub(r"\s*```$", "", raw_content)

            parsed = json.loads(raw_content)

            matches = []
            for pat in parsed.get("patterns", []):
                ev_list = [
                    LinguisticEvidence(
                        quote=e.get("quote", ""),
                        marker=e.get("marker"),
                        explanation=e.get("explanation", ""),
                    )
                    for e in pat.get("evidence", [])
                ]
                matches.append(
                    PatternMatch(
                        pattern_id=pat.get("pattern_id", "unknown"),
                        pattern_name=pat.get("pattern_name", pat.get("pattern_id", "Unknown").capitalize()),
                        category=pat.get("category", "Pattern"),
                        confidence=float(pat.get("confidence", 0.5)),
                        evidence=ev_list,
                        coaching_inquiry=pat.get("coaching_inquiry", ""),
                    )
                )

            # Sort matches by confidence descending
            matches.sort(key=lambda m: m.confidence, reverse=True)

            return DetectionResponse(
                primary_pattern=parsed.get("primary_pattern") or (matches[0].pattern_name if matches else "None"),
                friction_level=parsed.get("friction_level", "Low"),
                patterns=matches,
                executive_summary=parsed.get("executive_summary", "Linguistic analysis complete."),
                model_used=request.model or self.model,
            )

    def _detect_via_heuristics(self, request: DetectionRequest) -> DetectionResponse:
        """Heuristic rule-based analyzer when no LLM API key is present."""
        text_lower = request.text.lower()
        sentences = [s.strip() for s in re.split(r"[.!?\n]+", request.text) if len(s.strip()) > 3]

        pattern_scores: Dict[str, List[LinguisticEvidence]] = {}

        for pid, pdata in IDENTITY_PATTERNS.items():
            evidences: List[LinguisticEvidence] = []
            for marker in pdata["linguistic_markers"]:
                marker_lower = marker.lower()
                # Check for marker in text
                if marker_lower in text_lower:
                    # Find matching sentence
                    matching_sentences = [
                        s for s in sentences if marker_lower in s.lower()
                    ]
                    for s in matching_sentences[:2]:
                        evidences.append(
                            LinguisticEvidence(
                                quote=s,
                                marker=marker,
                                explanation=f"Contains tether keyword '{marker}', signaling {pdata['name']}.",
                            )
                        )
            if evidences:
                pattern_scores[pid] = evidences

        matches: List[PatternMatch] = []
        for pid, evidences in pattern_scores.items():
            pdata = IDENTITY_PATTERNS[pid]
            # Score based on evidence count (max 0.95)
            confidence = min(0.45 + (len(evidences) * 0.18), 0.92)
            matches.append(
                PatternMatch(
                    pattern_id=pid,
                    pattern_name=pdata["name"],
                    category=pdata["category"],
                    confidence=round(confidence, 2),
                    evidence=evidences,
                    coaching_inquiry=pdata["inquiry_prompt"],
                )
            )

        matches.sort(key=lambda m: m.confidence, reverse=True)

        if not matches:
            return DetectionResponse(
                primary_pattern="Grounded / Neutral",
                friction_level="Low",
                patterns=[],
                executive_summary="No acute identity tethers or friction patterns detected in this reflection.",
                model_used="Heuristic Rule-Engine (Deterministic Fallback)",
            )

        primary = matches[0]
        friction_level = "High" if primary.confidence >= 0.75 else ("Moderate" if primary.confidence >= 0.55 else "Low")
        summary = (
            f"Primary friction detected: {primary.pattern_name} ({primary.category}). "
            f"Found {len(primary.evidence)} linguistic tethers in reflection."
        )

        return DetectionResponse(
            primary_pattern=primary.pattern_name,
            friction_level=friction_level,
            patterns=matches,
            executive_summary=summary,
            model_used="Heuristic Rule-Engine (Deterministic Fallback)",
        )
