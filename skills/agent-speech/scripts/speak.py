import os
from skills.tts.scripts.synthesize import synthesize

def speak(text: str, out_path: str = "/tmp/agent_speech.wav") -> dict:
    """
    Synthesize speech for the agent to speak back to the user.
    Returns the same dict as tts.synthesize.
    """
    return synthesize(text=text, out_path=out_path)

__all__ = ["speak"]