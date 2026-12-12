---
name: undo
description: Safely go back to an earlier save. Use when the user types /undo or says "undo that", "go back", or "it was working before".
---

1. Run `git status`. If there are unsaved changes, list them in plain English and ask:
   "Throw these away, or keep them?"
   - Throw away: `git restore --staged --worktree .` (tracked files) — then list any new
     untracked files and ask before removing each one.
   - Keep: commit them first (`git add -A` then `git commit -m "WIP before undo"`).
2. Show the last 10 saves with `git log --oneline -10`, rewritten as a numbered list in
   plain English with how long ago each was.
3. Ask which save to go back to. Then undo the later saves with
   `git revert --no-edit <oldest-unwanted>^..HEAD` so nothing is ever permanently lost.
4. Never use `git reset --hard` or force-push.
5. Run `npm run check` and tell the user to refresh the browser.
