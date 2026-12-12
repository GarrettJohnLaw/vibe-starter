---
name: check
description: Run every safety check and explain any failure in plain English. Use when the user types /check or says "is everything ok?" or "something's broken".
---

1. Run `npm run check`.
2. If it passes, say so in one line.
3. If it fails, explain **which** check failed and **why** in plain English (formatting,
   code mistakes, type errors, a broken test, or the build). Then fix the real cause —
   never silence it with `@ts-ignore`, `any`, skipped tests, or by editing the check
   script — and run `npm run check` again until it passes.
4. If something is also broken in the browser, ask the user to describe or screenshot what
   they see, and check the browser console errors with them.
