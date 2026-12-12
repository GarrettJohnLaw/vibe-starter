---
name: save
description: Save a checkpoint of the current work (run checks, then commit). Use when the user types /save or says "save my progress".
---

1. Run `npm run check`. If it fails, fix the problem first and tell the user what was wrong
   in one plain sentence. Never skip or weaken a check to make it pass.
2. Run `git status` and `git diff --stat` to see what changed.
3. Stage the changes with `git add -A` and commit with a short, plain-English message
   describing what the user can now _see or do_ (e.g. "Add a contact form to the home page").
4. Tell the user: "Saved ✅ — <message>". Remind them they can `/undo` back to any save.
