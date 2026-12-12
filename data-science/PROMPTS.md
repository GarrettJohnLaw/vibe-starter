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

## 2. Codex or Claude Code (sets it up in this project)

Use from this project folder, in [Codex](https://openai.com/codex) or Claude Code. Both
read `AGENTS.md`, so they follow this project's safety rules. Paste:

```text
Read AGENTS.md and data-science/README.md first.

About me: [your background, e.g. "biology background, interested in drug development,
never programmed"]. Explain everything in plain English, one step at a time.

Set up the data-science track in the data-science/ folder:
1. Create a Python project there with uv (pyproject.toml + uv.lock), with pandas,
   matplotlib, seaborn, requests, jupyter and ruff. Explain what uv and each package are
   in one line each. Don't use pip.
2. Write data-science/get_data.py, which downloads the datasets listed in the README
   into data-science/data/ (git-ignored). Use the exact URLs from the README, handle
   ClinicalTrials.gov's nextPageToken paging, be polite to the APIs, and print what it
   saved. Run it and show me how many rows each file has.
3. Create data-science/01-neurons.ipynb for Project 1 ONLY: short markdown explanations
   between cells, starter code, "your turn" exercises with the answer hidden in a
   collapsible hint, and a "you've got it when..." check at the end. Cite the Allen
   Institute as the README says.
4. Show me how to open and run the notebook in VS Code (or with `uv run jupyter lab`).
5. Run `uv run ruff check data-science`, then commit with a plain-English message.

Do NOT build Projects 2-3 yet. I'll ask when I've finished Project 1. Never present
results as medical advice, and always state sample sizes.
```

---

## Tips

- **Stuck in a loop?** Start a new chat and paste the prompt again, adding "I've finished
  up to: ___".
- **An error you don't understand?** Paste the _whole_ error and ask "what does this mean
  in plain English?" before asking for a fix.
- **Show your work:** the capstone report (see README) is a great thing to put on GitHub
  and show to people in the industry.
