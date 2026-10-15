"""Pydantic data models for pattern detection requests and responses."""

from typing import List, Optional
from pydantic import BaseModel, Field


class LinguisticEvidence(BaseModel):
    quote: str = Field(description="Exact phrase or sentence indicating the identity pattern.")
    marker: Optional[str] = Field(default=None, description="Linguistic tether keyword or trigger phrase detected.")
    explanation: str = Field(description="Why this phrase signals the identified pattern.")


class PatternMatch(BaseModel):
    pattern_id: str = Field(description="Machine identifier for the pattern (e.g. shrinking, proving).")
    pattern_name: str = Field(description="Human-readable name of the pattern.")
    category: str = Field(description="Pattern archetype category.")
    confidence: float = Field(ge=0.0, le=1.0, description="Confidence score between 0.0 and 1.0.")
    evidence: List[LinguisticEvidence] = Field(default_factory=list, description="Extracted quotes and linguistic markers.")
    coaching_inquiry: str = Field(description="Targeted Socratic question to interrupt this pattern.")


class DetectionRequest(BaseModel):
    text: str = Field(min_length=5, description="Client transcript, journal entry, or reflection note to analyze.")
    context: Optional[str] = Field(default=None, description="Optional context (e.g. 'post-board reflection', 'quarterly review').")
    model: Optional[str] = Field(default=None, description="Optional model override (e.g. 'qwen2.5', 'hermes3').")


class DetectionResponse(BaseModel):
    primary_pattern: Optional[str] = Field(default=None, description="Dominant identity pattern detected, if any.")
    friction_level: str = Field(description="Overall identity friction level: 'Low', 'Moderate', or 'High'.")
    patterns: List[PatternMatch] = Field(default_factory=list, description="All detected patterns sorted by confidence.")
    executive_summary: str = Field(description="High-level synthesis for the coach or reviewer.")
    model_used: str = Field(description="Model or analyzer mode used for this run.")
