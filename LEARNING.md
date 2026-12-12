# Learning roadmap

You don't need to learn any of this before building. Build first; learn each idea when
your project needs it. Type `/teach` to have the AI teach you the next idea using your own
code, or `/teach <topic>` (e.g. `/teach git`) for a specific one.

Tick a box (`[x]`) when you could explain the idea to a friend. `/teach` ticks them for you.

---

## Level 1 — The page

What a website is made of: HTML (the content), CSS (the look), and components (reusable
pieces). In this project, CSS is written as Tailwind classes like `text-lg bg-stone-900`.

- [ ] Files and folders: what lives in `src/` and why
- [ ] Components: `App.tsx` is one; how to make another and use it
- [ ] Styling with Tailwind classes
- [ ] Mobile-first: why the site should look good on a phone first

**You've got it when:** you can find the text for any part of your page and change its
color yourself, without the AI.
**Ask the AI:** "Show me which line makes this button dark, and let me change it."
**Read more:** [MDN — Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development)

## Level 2 — Save points (git)

Git takes snapshots of your project. `/save` makes one; `/undo` goes back to one.

- [ ] What a commit is (a snapshot + a note)
- [ ] `git status`, `git diff`, `git log`: what changed, and when
- [ ] Why you save often
- [ ] Branches: a safe copy to try something risky

**You've got it when:** you can run `git log --oneline` and say what each line means.
**Ask the AI:** "Show me exactly what `/save` did, step by step."
**Read more:** [Learn Git Branching](https://learngitbranching.js.org) (a visual game)

## Level 3 — Going live

Your computer vs. the internet. GitHub stores your code; GitHub Pages serves your site.

- [ ] Local (`localhost:5173`) vs. live (your `github.io` address)
- [ ] Push: uploading your saves to GitHub
- [ ] What "build" and "deploy" mean
- [ ] Why the checks run before anything goes live

**You've got it when:** you change a word, push, and see it on your live site.
**Ask the AI:** "Walk me through what happens between my push and the site updating."

## Level 4 — Making it interactive

How a page remembers and reacts.

- [ ] State: a value the page remembers (like the text you're typing in the notes box)
- [ ] Events: reacting to clicks and typing
- [ ] Forms: collecting input and checking it
- [ ] State vs. saved data: why typed text vanishes on refresh but saved notes don't
      (this leads to Level 5)

**You've got it when:** you can add a click counter to the page without help.
**Ask the AI:** "Explain `useState` using my notes box as the example."
**Read more:** [react.dev — Quick Start](https://react.dev/learn)

## Level 5 — Data and the backend

Everything so far runs in the visitor's browser. To keep data after a refresh, or share it
between people, you need a server and a database.

Think of a restaurant: the **front end** is the dining room, the **server** is the kitchen,
the **database** is the pantry, and an **API** is the waiter carrying orders between them.

In this project: `src/api.ts` is the waiter, `server/app.ts` is the kitchen, and
`data/app.db` is the pantry.

- [ ] Front end vs. back end: what runs where
- [ ] APIs and requests: follow one note from the Add button to the database
- [ ] Databases: tables, rows, and columns (like a spreadsheet)
- [ ] SQL basics: `SELECT`, `WHERE`, `ORDER BY` (lessons 1–9 in `db/practice-queries.sql`)
- [ ] Counting and grouping: `COUNT`, `SUM`, `GROUP BY` (lessons 10–13)
- [ ] Joins: combining tables with `JOIN` and `LEFT JOIN` (lessons 14–22)
- [ ] Changing data safely: `INSERT`, `UPDATE`, `DELETE` and why `WHERE` matters
- [ ] Backups: why `/undo` can't bring data back
- [ ] Going live with data: why the live site has no database, and what Supabase is

**You've got it when:** you can write a query that shows each customer's total spending,
without looking at the lessons.
**Ask the AI:** "Add a 'done' checkbox to my notes, and show me every file you changed."
**Practice:** `npm run db:seed`, then `npm run db:examples`.
**Read more:** [SQLBolt](https://sqlbolt.com) (interactive SQL lessons) ·
[Supabase docs](https://supabase.com/docs)

## Level 6 — Logins and safety

Before anything with accounts, money, or personal data, learn these. Ask someone technical
to review your first version.

- [ ] Secrets: why API keys live in `.env`, and why `VITE_` ones are public
- [ ] Never trust the browser: anyone can change what it sends
- [ ] Logins: use a service (Supabase Auth, Clerk); never build your own
- [ ] Who can see what: making sure people only see their own data

**You've got it when:** you can say which of your keys are safe to be public and which
are not.
**Ask the AI:** "If a stranger opened my site's code in their browser, what could they see?"

## Level 7 — Working like a developer

Habits that make you faster and the AI more useful.

- [ ] Reading an error message (out loud, before pasting it)
- [ ] The browser's developer tools (right-click → Inspect)
- [ ] Tests: small programs that check your app still works
- [ ] Asking for options: "what are 2 ways to do this, and which do you recommend?"

**You've got it when:** you fix a small bug from the error message alone.
**Read more:** [The Odin Project](https://www.theodinproject.com) when you're ready to go deeper.

## Level 8 — Data science track (pandas + drug development)

A separate track for analysing real data in Python: neurons from the Allen Institute,
clinical trials, and FDA drug approvals. Start with
[`data-science/README.md`](data-science/README.md), or paste a prompt from
[`data-science/PROMPTS.md`](data-science/PROMPTS.md) into ChatGPT to learn in your browser.

- [ ] DataFrames: loading a CSV and looking around (`head`, `info`, `describe`)
- [ ] Selecting and filtering rows and columns
- [ ] Adding columns and cleaning messy values
- [ ] Aggregates: `groupby`, `value_counts`, pivot tables
- [ ] Combining tables with `merge` (pandas' version of SQL's JOIN)
- [ ] Charts with matplotlib/seaborn, each explained in one honest sentence
- [ ] Sample sizes, missing data, and "associated with" vs. "causes"

**You've got it when:** you finish the capstone: a 1-page report with 3 charts that you
could show someone in the pharmaceutical industry.
**Read more:** [Codecademy — Learn Data Analysis with Pandas](https://www.codecademy.com/learn/data-processing-pandas)
