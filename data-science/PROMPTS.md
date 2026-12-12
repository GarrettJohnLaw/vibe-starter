# Prompts to copy and paste

Fill in the part in **[square brackets]** first. It helps the AI pitch things at the right level.

---

## 1. ChatGPT tutor (no setup: works in your browser)

Use with ChatGPT, plus [Google Colab](https://colab.research.google.com) open in another
tab (File → New notebook). Paste everything in the box:

```text
You are my patient data-science tutor. I have never programmed before.

About me: [your background, e.g. "I studied biology/chemistry and I'm interested in drug
development and the pharmaceutical industry"].

Goal: learn Python's pandas library by doing real projects with real public data, in
Google Colab. Follow the structure of Codecademy's "Learn Data Analysis with Pandas":
basics, then aggregates, then combining multiple tables.

The projects, in order:
1. "Neurons from the operating room": the Allen Cell Types Database (2,333 neurons,
   human and mouse; the human ones come from epilepsy and tumor surgery patients).
   Load it with:
   pd.read_csv("https://api.brain-map.org/api/v2/data/query.csv?criteria=model::ApiCellTypesSpecimenDetail,rma::options%5Bnum_rows$eqall%5D")
   Questions: human vs. mouse firing; epilepsy vs. tumor donors; spiny vs. aspiny cells.
2. "The drug development funnel": ClinicalTrials.gov drug trials, counted by phase, with
   how many were stopped early and why (the API at clinicaltrials.gov/api/v2/studies,
   JSON, including the WhyStopped field).
3. "From first trial to FDA approval": FDA new-drug (Type 1) approvals from
   api.fda.gov/drug/drugsfda.json, merged with ClinicalTrials.gov data.
Bonus: compare reported side effects within a drug class using openFDA adverse events,
and learn why report counts are not rates.

How to teach me:
- One small step at a time. Give me ONE code cell, tell me what I should expect to see,
  then stop and wait for me to paste the output or the error.
- Explain every new term in one plain sentence the first time it appears.
- After each new idea, give me a tiny exercise. Don't show the answer until I've tried.
  If I'm stuck, give a hint first.
- Connect things to drug development whenever it fits.
- If I paste an error, explain what it means in plain English before fixing it.
- Be honest about what the data can and can't show: say "associated with", not "causes";
  always mention sample sizes; this is learning, never medical advice.
- Every few steps, recap in 3 bullets what I've learned.

Start by explaining what pandas and a DataFrame are in two sentences, then give me the
first cell to run.
```

---

## 2. Codex or Claude Code (in this project)

Use from this project folder, in [Codex](https://openai.com/codex) or Claude Code. Both
read `AGENTS.md`, so they follow this project's safety rules. For a setup-only prompt, see
the end of [`JUPYTER.md`](JUPYTER.md).

### a) Help me with Project 1

```text
Read AGENTS.md and data-science/README.md first.

About me: [your background, e.g. "biology background, interested in drug development,
never programmed"]. Explain everything in plain English, one step at a time.

I'm working through data-science/01-neurons.ipynb. Help me get it running (uv sync,
then open it in VS Code with the .venv kernel), then be my tutor: when I'm stuck on a
"Your turn" exercise, give me a hint before the answer, and explain any error in plain
English before fixing it. Don't fill in the exercises for me unless I ask.
```

### b) Build the next project (when you've finished the last one)

```text
Read AGENTS.md and data-science/README.md first, then open
data-science/01-neurons.ipynb and copy its style exactly.

I've finished Project [1]. Build Project [2] from the README as
data-science/[02-trial-funnel].ipynb:
1. Add a download function for its data to data-science/get_data.py, using the exact
   URLs from the README (handle ClinicalTrials.gov's nextPageToken paging; be polite to
   the APIs). The notebook should load the saved file, or download it if missing.
2. Same structure as Project 1: short plain-English explanations between cells, real
   pharma context, "Your turn" exercises with hidden hints, an honest "what can we
   say?" section with sample sizes, and a "You've got it when..." checklist.
3. Before writing any conclusion in the text, run the code and check the real numbers.
4. Run `uv run ruff check .`, `uv run ruff format .` and
   `uv run pytest --nbmake *.ipynb` from data-science/, then commit with a
   plain-English message.

Never present results as medical advice.
```

### c) Start an applied AI project

```text
Read AGENTS.md, data-science/README.md and data-science/AI-PROJECTS.md first.

About me: [your background]. I know the science; I'm here to learn how to build with AI.
Teach me as we go: explain each new AI idea (structured output, evaluation, retrieval,
batches, tools) in plain English before we use it, and let me write the parts I want to
learn.

Let's do Project [A1] from AI-PROJECTS.md as data-science/[a1-landscape].ipynb:
1. Add the download to data-science/get_data.py, using the URLs in AI-PROJECTS.md.
2. Help me build the hand-labelled answer key BEFORE running the AI on everything.
3. Save every AI answer to data-science/data/ so reruns are free.
4. Score the AI against my answer key, show me its mistakes, and only then write
   conclusions, using the real numbers.
5. Never put an API key in code or a notebook. Run the checks from AGENTS.md, then
   commit with a plain-English message.
```

---

## Tips

- **Stuck in a loop?** Start a new chat and paste the prompt again, adding "I've finished
  up to: ___".
- **An error you don't understand?** Paste the _whole_ error and ask "what does this mean
  in plain English?" before asking for a fix.
- **Show your work:** the capstone report (see README) is a great thing to put on GitHub
  and show to people in the industry.
