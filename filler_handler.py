# filler_handler.py
"""
FillerInterruptionHandler: A lightweight extension layer for LiveKit Agents.
It detects filler speech and prevents false interruptions during TTS playback.
"""

import re
import asyncio
from config import IGNORED_WORDS, CONFIDENCE_THRESHOLD

class FillerInterruptionHandler:
    """
    Handles filler vs real user interruptions during LiveKit agent speech.
    Integrates cleanly with LiveKit callbacks.
    """

    def __init__(self, agent):
        self.agent = agent
        self.agent_speaking = False
        self.ignored_words = set(IGNORED_WORDS)

    async def update_agent_speaking(self, speaking: bool):
        """Update whether the agent is currently speaking."""
        self.agent_speaking = speaking

    def is_filler_only(self, text: str, confidence: float = 1.0) -> bool:
        """Check if input is only filler words or silence."""
        clean_text = re.sub(r"[^a-zA-Z\s]", "", text.lower()).strip()
        if not clean_text:
            return True

        words = clean_text.split()
        if all(w in self.ignored_words for w in words) and confidence >= CONFIDENCE_THRESHOLD:
            return True
        return False

    async def handle_transcription(self, transcript_event):
        """
        Called on each ASR transcription event.
        transcript_event must have `text` and optional `confidence`.
        """
        text = transcript_event.text
        conf = getattr(transcript_event, "confidence", 1.0)

        if self.agent_speaking:
            if self.is_filler_only(text, conf):
                print(f"[IGNORED filler while speaking]: {text}")
                return
            else:
                print(f"[REAL INTERRUPTION detected]: {text}")
                await self.agent.stop_speaking()
        else:
            print(f"[USER SPEECH while quiet]: {text}")
