# config.py
"""
Configuration file for filler detection.
"""

# Filler words to ignore when the agent is speaking
IGNORED_WORDS = ["uh", "umm", "hmm", "haan", "huh", "ahh"]

# Minimum confidence required from ASR before we consider the text valid
CONFIDENCE_THRESHOLD = 0.7
