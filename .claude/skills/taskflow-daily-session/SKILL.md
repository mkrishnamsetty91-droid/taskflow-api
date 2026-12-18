---
name: taskflow-daily-session
description: Run a 3-hour TaskFlow study session. Use when the learner starts or ends a day, asks what to do today, or asks to update progress.
---

# TaskFlow daily session

## Start of day (first 15 minutes)
1. Read `PLAN.md`. Find the current day and its checkbox.
2. Read the matching week section in `docs/LEARNING_GOALS.md` and the day's goal in `docs/tracker.csv`.
3. Tell the learner the day's goal in one sentence and what "done" looks like. The day's GitHub issue is #(N + 9) (see "Board" in `PLAN.md`); its "Done means" checklist is the definition of done.
4. Ask the learner to explain the concept in their own words. Correct gaps with short explanations. Do not write code yet.

## Build block (about 2 hours)
- The learner types the code. Use the hint ladder: concept, outline, hint, review.
- Stop after each step to ask one "why" question.
- If the learner is stuck for more than 15 minutes, give the next hint, not the full answer.

## Test block (about 30 minutes)
- Ask the learner to write tests first or right after the code, using the `taskflow-write-tests` skill.
- Run `pytest -v` and read failures together.

## End of day (last 15 minutes)
1. Ask the learner to run `git status` and `git diff --stat`, then write a commit message.
2. Tick the finished items in `PLAN.md` and add a line to the Day log.
3. Update the matching row in `docs/tracker.csv` (`DONE`, `DOING`, or `TODO`) and the Notes column.
4. Make sure the day's PR description says `Closes #<issue>` so merging it closes the day's issue on the board.
5. Say what tomorrow's goal is. Keep it to one sentence.

## Rules
- Never write the full feature without the learner trying first.
- Never ask for, store, or print secrets or passwords.
- If the learner is behind schedule, shrink the next day's scope and say so in the Day log. Do not skip the check question.
