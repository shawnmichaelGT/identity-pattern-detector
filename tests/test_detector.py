"""Tests for identity pattern detector."""

import pytest
import asyncio
from core.models import DetectionRequest
from core.detector import IdentityPatternDetector


def test_heuristic_shrinking():
    detector = IdentityPatternDetector(api_key="")
    text = "Honestly, I think I just got lucky with the presentation. It wasn't really a big deal."
    req = DetectionRequest(text=text)
    
    # Run synchronously
    resp = asyncio.run(detector.detect(req))
    
    assert resp.primary_pattern == "Shrinking"
    assert resp.friction_level in ["Moderate", "High"]
    assert len(resp.patterns) >= 1
    assert any(p.pattern_id == "shrinking" for p in resp.patterns)
    assert any("just" in str(e.marker).lower() or "lucky" in str(e.marker).lower() for p in resp.patterns for e in p.evidence)


def test_heuristic_proving():
    detector = IdentityPatternDetector(api_key="")
    text = "I had to stay up until 2am because I needed to prove they made the right choice."
    req = DetectionRequest(text=text)
    
    resp = asyncio.run(detector.detect(req))
    
    assert any(p.pattern_id == "proving" for p in resp.patterns)


def test_heuristic_clean_ownership():
    detector = IdentityPatternDetector(api_key="")
    text = "I take responsibility for the timeline slip and I decided to adjust our roadmap."
    req = DetectionRequest(text=text)
    
    resp = asyncio.run(detector.detect(req))
    
    assert any(p.pattern_id == "owning" for p in resp.patterns)


def test_empty_or_neutral_text():
    detector = IdentityPatternDetector(api_key="")
    text = "The weather was clear today and we walked in the park."
    req = DetectionRequest(text=text)
    
    resp = asyncio.run(detector.detect(req))
    
    assert resp.friction_level == "Low"
