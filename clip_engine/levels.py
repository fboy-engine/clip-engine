"""Gate levels. GATE_LEVEL 0 (default) = the strict gates. 1..3 loosen ONLY the quality numbers picked with pick(); the streamer-block
boundary, the cam rule, the -14 LUFS loudness, hook words and ending on a word end are never touched by a level."""
import os

try:
    LEVEL = max(0, min(3, int(os.environ.get("GATE_LEVEL", "0") or 0)))
except ValueError:
    LEVEL = 0


def pick(strict, *looser):
    """strict at level 0, else looser[level-1]."""
    return strict if LEVEL <= 0 else looser[min(LEVEL, len(looser)) - 1]
