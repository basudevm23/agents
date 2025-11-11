# main_interrupt_demo.py
"""
Simple test harness to demonstrate filler interruption handling
without needing LiveKit credentials.
"""

import asyncio
from filler_handler import FillerInterruptionHandler


class MockEvent:
    """Mock ASR event object."""
    def __init__(self, text, confidence=1.0):
        self.text = text
        self.confidence = confidence


class MockAgent:
    """Simulated LiveKit agent for demo purposes."""
    async def stop_speaking(self):
        print("🛑 Agent TTS stopped!")


async def run_demo():
    agent = MockAgent()
    handler = FillerInterruptionHandler(agent)

    print("\n===== 🎤 Starting Interruption Handler Demo =====\n")

    # Agent starts speaking
    await handler.update_agent_speaking(True)
    print("🔊 Agent is speaking...\n")

    # Simulated ASR events
    await handler.handle_transcription(MockEvent("umm hmm"))
    await handler.handle_transcription(MockEvent("uh okay stop"))
    await handler.handle_transcription(MockEvent("wait one second"))

    # Agent stops speaking
    await handler.update_agent_speaking(False)
    print("\n🔇 Agent is now quiet...\n")

    await handler.handle_transcription(MockEvent("umm"))
    await handler.handle_transcription(MockEvent("hello there"))


if __name__ == "__main__":
    asyncio.run(run_demo())
