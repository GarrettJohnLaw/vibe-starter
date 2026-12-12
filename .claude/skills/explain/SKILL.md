---
name: explain
description: Explain the project, a file, or the last change in plain English for a non-programmer. Use when the user types /explain or asks "what does this do?" or "how does this work?".
---

Explain to someone who has never programmed:

- If they named a file or feature, explain that. Otherwise explain the most recent change
  (`git show --stat HEAD` and the diff).
- Start with **what it does for the person using the app**, then how it works in at most
  5 short bullets. Use an everyday analogy where it helps.
- Define any technical word the first time you use it.
- End with one thing they could try changing themselves, and exactly where.
- Do not change any files.
