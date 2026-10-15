"""Run test suite without third-party test runners."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest
import asyncio
from core.models import DetectionRequest
from core.detector import IdentityPatternDetector


class TestPatternDetector(unittest.TestCase):
    def setUp(self):
        self.detector = IdentityPatternDetector(api_key="")

    def test_shrinking_detection(self):
        text = "Honestly, I think I just got lucky with the presentation. It wasn't really a big deal."
        req = DetectionRequest(text=text)
        resp = asyncio.run(self.detector.detect(req))
        self.assertEqual(resp.primary_pattern, "Shrinking")
        self.assertIn(resp.friction_level, ["Moderate", "High"])
        self.assertTrue(any(p.pattern_id == "shrinking" for p in resp.patterns))

    def test_proving_detection(self):
        text = "I had to stay up until 2am because I needed to prove they made the right choice."
        req = DetectionRequest(text=text)
        resp = asyncio.run(self.detector.detect(req))
        self.assertTrue(any(p.pattern_id == "proving" for p in resp.patterns))

    def test_ownership_detection(self):
        text = "I take responsibility for the timeline slip and I decided to adjust our roadmap."
        req = DetectionRequest(text=text)
        resp = asyncio.run(self.detector.detect(req))
        self.assertTrue(any(p.pattern_id == "owning" for p in resp.patterns))

    def test_neutral_text(self):
        text = "The weather was clear today and we walked in the park."
        req = DetectionRequest(text=text)
        resp = asyncio.run(self.detector.detect(req))
        self.assertEqual(resp.friction_level, "Low")


if __name__ == "__main__":
    unittest.main()
