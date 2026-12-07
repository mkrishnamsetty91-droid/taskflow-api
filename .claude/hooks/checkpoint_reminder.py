"""Stop hook: ask Claude for a checkpoint when HANDOVER.md is 2+ hours stale.

Runs every time Claude finishes a turn. It stays silent unless BOTH are true:
- this session has been running for at least INTERVAL, and
- docs/HANDOVER.md was last changed at least INTERVAL ago.
So short sessions never trigger it, and a fresh checkpoint resets the clock.
"""

import json
import sys
import tempfile
import time
from pathlib import Path

INTERVAL_SECONDS = 2 * 60 * 60  # 2 hours

PROJECT_ROOT = Path(__file__).resolve().parents[2]
HANDOVER = PROJECT_ROOT / "docs" / "HANDOVER.md"
STATE_DIR = Path(tempfile.gettempdir()) / "taskflow-checkpoint"


def session_start(session_id: str, now: float) -> float:
    """Remember when this hook first saw the session; return that time."""
    STATE_DIR.mkdir(exist_ok=True)
    marker = STATE_DIR / f"{session_id}.start"
    if marker.exists():
        return float(marker.read_text())
    marker.write_text(str(now))
    return now


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        payload = {}

    # Claude is already continuing because of this hook: don't loop.
    if payload.get("stop_hook_active"):
        return 0

    now = time.time()
    session_id = str(payload.get("session_id") or "unknown")
    started = session_start(session_id, now)
    last_saved = HANDOVER.stat().st_mtime if HANDOVER.exists() else 0.0

    if now - max(started, last_saved) < INTERVAL_SECONDS:
        return 0

    print(
        json.dumps(
            {
                "decision": "block",
                "reason": (
                    "docs/HANDOVER.md has not been updated for 2+ hours. "
                    "Run the taskflow-checkpoint skill now (one short edit), "
                    "then finish your reply."
                ),
            }
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
