LiveKit Voice Interruption Handler — basudevm23

Branch: `feature/livekit-interrupt-handler-basudevm`  
Goal: Extend LiveKit Agents to intelligently ignore filler speech while maintaining real-time responsiveness.

Overview
Implements filler detection to prevent false interruptions during TTS playback.  
When a user says meaningful phrases like “wait” or “stop,” the agent halts immediately. 

Files Added
- `filler_handler.py` — Handles filler detection and filtering
- `config.py` — Stores configurable ignored filler words
- `main_interrupt_demo.py` — Local test demo
