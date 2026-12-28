"""PreToolUse hook: block commits on main and pushes to main.

Runs before every Bash or PowerShell command Claude wants to run.
- `git commit` while the current branch is main -> blocked.
- `git push` that targets main (explicit `main`, `HEAD:main`, `--all`,
  `--mirror`, or a bare `git push` while on main) -> blocked.
Exit code 2 blocks the command and shows stderr to Claude.
See .claude/skills/taskflow-git-workflow/SKILL.md for the workflow.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

PROTECTED = "main"
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Split a command line into pieces at ; && || | and newlines.
SEGMENT_SPLIT = re.compile(r"&&|\|\||[;|\n]")
GIT_SUBCOMMAND = re.compile(r"\bgit(?:\s+-(?:C|c)\s+\S+|\s+--?[\w-]+(?:=\S+)?)*\s+(commit|push)\b(.*)")


def current_branch() -> str:
    try:
        result = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )
        return result.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def push_targets_main(args: str, branch: str) -> bool:
    tokens = [t.strip("'\"") for t in args.split()]
    if any(t in ("--all", "--mirror") for t in tokens):
        return True
    positional = [t for t in tokens if not t.startswith("-")]
    refspecs = positional[1:]  # first positional is the remote
    for ref in refspecs:
        dest = ref.split(":")[-1].lstrip("+")
        if dest in (PROTECTED, f"refs/heads/{PROTECTED}"):
            return True
    # Bare `git push` / `git push origin` pushes the current branch.
    return not refspecs and branch == PROTECTED


def block(reason: str) -> int:
    print(
        f"Blocked by protect_main hook: {reason}\n"
        "main only changes through a pull request. Create a branch "
        "(git switch -c <type>/<topic>), commit there, push the branch, "
        "and open a PR. See the taskflow-git-workflow skill.",
        file=sys.stderr,
    )
    return 2


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    command = (payload.get("tool_input") or {}).get("command") or ""
    if "git" not in command:
        return 0

    branch = None
    for segment in SEGMENT_SPLIT.split(command):
        match = GIT_SUBCOMMAND.search(segment)
        if not match:
            continue
        if branch is None:
            branch = current_branch()
        action, args = match.group(1), match.group(2)
        if action == "commit" and branch == PROTECTED:
            return block("you are on main and tried to commit.")
        if action == "push" and push_targets_main(args, branch):
            return block("this push would update main.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
