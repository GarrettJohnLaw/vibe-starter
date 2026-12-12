# My App

A starter project for building a website with an AI assistant, even if you've never coded.
You describe what you want; the AI writes the code. This project comes with **guardrails**
so the AI can't easily break things, delete your work, or leak passwords.

## One-time setup (about 15 minutes)

1. **Install Node.js** (the engine that runs the project): download the **LTS** version
   from <https://nodejs.org> and run the installer.
2. **Install an editor**: [VS Code](https://code.visualstudio.com) or
   [Cursor](https://cursor.com). When it suggests extensions for this project, click
   **Install**.
3. **Install Claude Code** (your AI assistant): follow <https://claude.com/claude-code>.
4. Open this folder in your editor, open the **Terminal** (menu: _Terminal → New
   Terminal_), and run:

   ```bash
   npm install
   ```

## Every day

In the terminal, start the app:

```bash
npm run dev
```

Your browser opens to your site at <http://localhost:5173>. Leave that terminal running.
Open a **second** terminal and start your AI:

```bash
claude
```

Then just ask for things in plain English:

> "Turn this into a page for my dog-walking business, with my prices and a contact button."

> "Make the button green and bigger on phones."

The browser updates by itself as the AI makes changes.

### Magic words

Type these to the AI at any time:

| Type       | What happens                                                        |
| ---------- | ------------------------------------------------------------------- |
| `/save`    | Checks everything works, then saves a checkpoint                    |
| `/undo`    | Shows your checkpoints and safely goes back to one                  |
| `/check`   | Runs all the safety checks and explains any problem                 |
| `/explain` | Explains what just changed (or any file) in plain English           |
| `/teach`   | Teaches you the next idea from your own code, with a quick question |

**Save often.** Every save is a point you can always get back to.

**Want to understand what you're building?** [`LEARNING.md`](LEARNING.md) is a step-by-step
roadmap, from "what's a component" to databases and logins. Type `/teach` to work through
it at your own pace.

**Into data and drug development?** The [`data-science/`](data-science/README.md) track
teaches Python's pandas with real neuroscience, clinical-trial and FDA data, and includes
ready-made prompts for ChatGPT and Codex.

## Your database

Your app has a real database. The notes on the home page are saved in it, so they're
still there after you refresh. It's a single file, `data/app.db`, that lives only on
your computer. It's never uploaded, and the live site doesn't have it (see below).

**Learn SQL**, the language for asking a database questions:

```bash
npm run db:seed       # load sample café data: customers, a menu, and orders
npm run db:examples   # run 25 short lessons and see the results
```

The lessons are in [`db/practice-queries.sql`](db/practice-queries.sql), from
`SELECT * FROM customers` up to joining three tables. Try your own:

```bash
npm run sql -- "SELECT name, price FROM menu_items WHERE price < 4"
```

That's read-only, so it can't change anything. To change data, add `--write`. A backup is
made first:

```bash
npm run sql -- --write "UPDATE menu_items SET price = 3.25 WHERE name = 'Espresso'"
```

**Backups:** `npm run db:backup` saves a copy in `data/backups/`. `/undo` restores code,
**not** data, so back up before big changes. To see your tables like a spreadsheet,
install the recommended _SQLite Viewer_ extension and click `data/app.db`.

## The guardrails

- **Safety checks** (`npm run check`): formatting, a code-mistake finder, type checking,
  tests, and a full build. The AI is told not to call anything "done" until they pass.
- **Blocked commands**: the AI can't run commands that permanently delete files or
  history, use admin rights, or read your secrets file. It also can't delete your
  database, drop a table, or run an `UPDATE`/`DELETE` without a `WHERE`. If it tries,
  it's stopped and told why.
- **Secrets stay secret**: passwords and API keys go in a file named `.env`, which is never
  uploaded. Copy `.env.example` to `.env` to start one. ⚠️ Anything named `VITE_...` _is_
  visible to the public, so never put a secret key there.
- **GitHub checks**: if you put this on GitHub, the same checks run on every upload. A
  red ❌ means something broke; tell the AI "the GitHub check failed, please fix it".

## Putting it on the internet

When you're ready to share it:

1. Create a free [GitHub](https://github.com) account, then ask the AI: _"Help me put this
   project on GitHub as a public repository."_
2. On GitHub, open your project → **Settings** → **Pages**. Under **Source**, choose
   **GitHub Actions**. (One-time click.)
3. Ask the AI to upload your latest changes. After a minute or two your site is live at
   `https://<your-username>.github.io/<project-name>/`.

From then on, each time you upload changes, GitHub runs the safety checks and, **only if
they all pass**, updates your live site. A broken version never goes live.

⚠️ A public project means anyone can read your code, which is why secrets must only ever
live in `.env`.

⚠️ **The live site has no database.** GitHub Pages only serves the page itself, so the
notes box shows "can't reach the database" there. When you want saved data online, ask
the AI about Supabase (Level 5 in `LEARNING.md`).

## When you're stuck

- **The page is blank or shows an error**: copy the error (or take a screenshot) and paste
  it to the AI.
- **It used to work**: type `/undo`.
- **The AI goes in circles**: type `/clear` to start fresh, then describe the goal again in
  one or two sentences.
- **Before adding payments, logins, or anything with personal data**: ask someone
  technical to look it over.

## What's inside (for the curious)

| Thing            | What it is                                            |
| ---------------- | ----------------------------------------------------- |
| `src/App.tsx`    | Your home page. Start here                            |
| `src/*.test.tsx` | Tests: small programs that check your app still works |
| `server/`        | The back end: the API and database setup              |
| `db/`            | Sample data and SQL lessons                           |
| `data/app.db`    | Your database (never uploaded)                        |
| `AGENTS.md`      | The rules the AI follows in this project              |
| `.claude/`       | AI settings and the safety guard                      |
| `.env`           | Your secrets (you create it; never uploaded)          |

Built with React, TypeScript, Tailwind CSS and Vite.
