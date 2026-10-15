"""Core pattern detection package."""
from .models import DetectionRequest, DetectionResponse, PatternMatch, LinguisticEvidence
from .patterns import IDENTITY_PATTERNS
from .detector import IdentityPatternDetector

__all__ = [
    "DetectionRequest",
    "DetectionResponse",
    "PatternMatch",
    "LinguisticEvidence",
    "IDENTITY_PATTERNS",
    "IdentityPatternDetector",
]
