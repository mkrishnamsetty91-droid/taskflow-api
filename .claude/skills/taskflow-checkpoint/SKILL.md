---
name: taskflow-checkpoint
description: Save a short progress checkpoint to docs/HANDOVER.md so work survives a crash, power cut or closed session. Use when the checkpoint hook asks for one, when the learner says "checkpoint" or "save progress", or before a break.
---

# Checkpoint: save progress to HANDOVER.md

Goal: a new session that reads only `docs/HANDOVER.md` can carry on exactly where this one stopped. Keep it cheap: a checkpoint is one small edit, not a review.

## Steps
1. Get the time: run `date '+%Y-%m-%d %H:%M'`.
2. Work from what you already know in this session. Do not re-read PLAN.md, the goals docs or the code. `docs/HANDOVER.md` is short: read it only if it is not already in context.
3. Edit section 3, "Current state":
   - First line: `Last checkpoint: <date time>`.
   - `Day N of 30`.
   - Done this session: at most 5 bullets.
   - In progress: the file(s) being worked on and where the learner stopped (function, test, error message).
4. Edit section 4, "Next action": 1 to 5 concrete steps, the first one doable straight away.
5. Replace stale bullets instead of appending. HANDOVER.md holds the current state only: history belongs in the Day log in PLAN.md. Keep the file under about 60 lines.

## Do not
- Tick PLAN.md checkboxes, write the Day log or update `docs/tracker.csv`. That is the end-of-day routine in `taskflow-daily-session`.
- Commit or push unless the learner asks.

## Finish
Reply with one line, `Checkpoint saved (<time>).`, then carry on with what the learner was doing.
