"""Taxonomy of unconscious identity patterns and linguistic tethers."""

from typing import Dict, List, Any

IDENTITY_PATTERNS: Dict[str, Dict[str, Any]] = {
    "shrinking": {
        "id": "shrinking",
        "name": "Shrinking",
        "category": "Diminishment",
        "description": "Subtle minimization of capability, authority, wins, or presence. Deferring ownership to external circumstance or luck.",
        "core_belief": "If I am seen fully, I will be exposed or criticized. Staying small is safer.",
        "linguistic_markers": [
            "just",
            "got lucky",
            "anyone could have",
            "not a big deal",
            "probably wrong, but",
            "sorry to bother",
            "kind of",
            "sort of",
            "little win",
            "didn't really do much"
        ],
        "friction_signals": [
            "Downplaying major accomplishments immediately after achieving them",
            "Softening decisive statements with hedge words or qualifiers",
            "Yielding airtime or leadership authority in critical moments"
        ],
        "inquiry_prompt": "What becomes possible if you let that accomplishment stand without shrinking it?"
    },
    "proving": {
        "id": "proving",
        "name": "Proving",
        "category": "Over-Compensation",
        "description": "Chronic drive to validate worth through output, credentials, hours worked, or intellectual dominance. Inability to rest without guilt.",
        "core_belief": "My worth is equal to my performance. If I slow down, I am obsolete.",
        "linguistic_markers": [
            "had to make sure",
            "worked until 2am",
            "needed to prove",
            "they need to see",
            "if I don't do it perfectly",
            "have to show them",
            "relentless",
            "can't afford to look weak"
        ],
        "friction_signals": [
            "Exhaustion tied to an ongoing need for external validation",
            "Over-prepping far beyond what is required for competence",
            "Treating every meeting as an audition for your seat at the table"
        ],
        "inquiry_prompt": "Who are you trying to convince in that room—them, or yourself?"
    },
    "over_functioning": {
        "id": "over_functioning",
        "name": "Over-Functioning",
        "category": "Boundary Collapse",
        "description": "Absorbing responsibilities, emotional regulation, and execution that belong to others. Masking anxiety through frantic problem-solving.",
        "core_belief": "If I don't carry this, everything will fall apart. Nobody else can do this right.",
        "linguistic_markers": [
            "had to step in",
            "faster if I just do it myself",
            "nobody else was handling it",
            "I couldn't just let them fail",
            "I ended up rewriting the whole thing",
            "responsible for everyone"
        ],
        "friction_signals": [
            "Stepping in to rescue colleagues or direct reports before they ask",
            "Chronic resentment towards others for 'not stepping up'",
            "Treating other people's distress as an emergency you must fix"
        ],
        "inquiry_prompt": "What are you preventing your team from learning when you step in to rescue them?"
    },
    "avoiding": {
        "id": "avoiding",
        "name": "Avoiding",
        "category": "Deflection",
        "description": "Postponing high-leverage discomfort through busywork, over-analysis, or shifting the subject away from emotional reality.",
        "core_belief": "Facing this conflict or decision will lead to irreversible disruption or failure.",
        "linguistic_markers": [
            "need more data",
            "not the right timing",
            "we should revisit next quarter",
            "I've been meaning to talk to them but",
            "focusing on the operational side first",
            "putting it on the backburner"
        ],
        "friction_signals": [
            "Endless research cycles on decisions that already have sufficient data",
            "Dodging clear performance conversations with low performers",
            "Intellectualizing feelings rather than acknowledging felt tension"
        ],
        "inquiry_prompt": "What is the conversation you know you need to have, that you are waiting for the 'right time' to initiate?"
    },
    "defending": {
        "id": "defending",
        "name": "Defending",
        "category": "Armor",
        "description": "Preemptive justification and guarding against feedback or vulnerability. Viewing questions or observations as implicit attacks.",
        "core_belief": "Admitting a gap or flaw will be used as a weapon against me.",
        "linguistic_markers": [
            "in my defense",
            "to be fair to me",
            "they don't understand the context",
            "I was specifically told to",
            "that wasn't my fault",
            "if you look at the circumstances"
        ],
        "friction_signals": [
            "Immediate counter-arguments when receiving neutral observations",
            "Building elaborate cases to prove prior decisions were completely correct",
            "Inability to say 'I was wrong' without attaching an explanation"
        ],
        "inquiry_prompt": "If you dropped the defense right now, what is the simple truth underneath it?"
    },
    "owning": {
        "id": "owning",
        "name": "Grounded Ownership",
        "category": "Aligned Presence",
        "description": "Sovereign, non-defensive accountability. Clear distinction between identity and circumstance. Direct, calm communication.",
        "core_belief": "My worth is inherent. I can hold high standards and high self-compassion simultaneously.",
        "linguistic_markers": [
            "I take responsibility for",
            "here is what I chose",
            "I decided to",
            "I missed that",
            "moving forward, I will",
            "clear boundary"
        ],
        "friction_signals": [
            "Positive marker: direct accountability without self-flagellation or blame",
            "Clean boundaries communicated without hostility or apology"
        ],
        "inquiry_prompt": "How can you anchor this grounded stance into the rest of your week?"
    }
}
