# Applied AI projects: life-science questions, answered with LLMs

A second track, for when you already know the science and want to learn how to build with
AI. Each project teaches **one AI skill** on real public data, and ends with something
you can show: a chart, a table of how accurate the AI was, a small app.

They build on each other, so do them in order. The data is the same public data as the
pandas track (ClinicalTrials.gov, FDA, PubMed), so the pandas projects help here, but you
don't need to finish them first.

| #   | Project                   | The AI skill you learn                                     | Data               |
| --- | ------------------------- | ---------------------------------------------------------- | ------------------ |
| A1  | Pipeline landscape tagger | Calling a model, structured output, **measuring accuracy** | ClinicalTrials.gov |
| A2  | Why trials stop           | Beating a simple baseline, error analysis                  | ClinicalTrials.gov |
| A3  | Ask the label             | Retrieval and citations: answers you can check             | FDA drug labels    |
| A4  | Literature scout          | Extracting facts from hundreds of papers, batch jobs       | PubMed             |
| A5  | Landscape agent           | Tool use: letting the model decide what to look up         | All of the above   |

---

## Before you start (once)

1. **Add the library** (from `data-science/`):

   ```bash
   uv add anthropic
   ```

2. **Sign in.** Make a Claude Console account at <https://platform.claude.com> (it's
   separate from a claude.ai chat subscription and is billed per use). Then either:
   - run `ant auth login` in the terminal: a browser sign-in, no key to copy, and the
     library finds it automatically; **or**
   - create an API key in the Console and put it in the `.env` file at the top of this
     project as `ANTHROPIC_API_KEY=...`. Git ignores `.env`, so the key never gets
     uploaded.

3. **Set a monthly spend limit** in the Console before you run anything. Every project
   below costs a few dollars at most, and a limit means a bug can't cost more.

**Which model?** Start with `claude-opus-5-5` (the most capable everyday model). Part of
Project A1 is measuring whether the much cheaper `claude-haiku-5-5` is good enough for the
job. Prices change; check <https://platform.claude.com/docs/en/about-claude/pricing>.

**Three habits that save money and grief:**

- **Save every AI answer to a file** in `data-science/data/` the first time, and read it
  from there afterwards. You pay once, and your results stay the same between runs.
- **Never put a key in code, a notebook, or a commit.** The AI helper in this project
  can't read `.env`, on purpose.
- **The live website can't hold a key.** Anything published on GitHub Pages runs in the
  visitor's browser, where anyone could read a key. So run the AI on your computer, save
  the results as a CSV, and publish the CSV.

---

## A1. Pipeline landscape tagger 🗺️

**The question:** what is actually in development for a disease, grouped by how the drugs
work?

Pick a disease area you know well. Two to start from, both checked:

- Heart failure with preserved ejection fraction (HFpEF): **253** drug trials.
- Cardiac or myocardial fibrosis: **162** trials.

**What to build:**

1. Download the trials (title, interventions, phase, sponsor, status) with pandas.
2. Write a prompt asking the model to tag each trial's drug with a fixed set of labels you
   choose: **mechanism class** (e.g. SGLT2 inhibitor, mineralocorticoid antagonist,
   GLP-1 agonist, anti-fibrotic, other), **modality** (small molecule, antibody, gene
   therapy, device, ...) and the **molecular target** if it's named.
3. Use **structured output**: give the model a schema (a Pydantic class, with
   `client.messages.parse()`) so every answer comes back as clean fields, not prose.
4. **Measure it.** Before running the AI on everything, hand-label 40 trials yourself.
   That's your answer key. Then score the AI against it: how often is each field right?
   Which trials does it get wrong, and why?
5. Run the same thing with `claude-haiku-5-5` and compare accuracy and cost.

**You'll end with:** a landscape chart (trials by mechanism × phase), an accuracy table
for two models, and a list of the mistakes the AI made.

**What you're really learning:** an AI result without an accuracy number is an opinion.
The hand-labelled answer key is the most important file in the project.

**Rough cost:** ~250 trials is a dollar or two on Opus, a few cents on Haiku.

---

## A2. Why trials stop 🛑

**The question:** when drug trials end early, what are the real reasons?

ClinicalTrials.gov has **20,593 terminated drug trials**, most with a free-text
`WhyStopped` field ("slow accrual", "sponsor decision", "futility at interim analysis").

**What to build:**

1. Choose 5–7 categories: enrollment, efficacy/futility, safety, business/funding,
   logistics, COVID-19, other.
2. **Baseline first:** a simple keyword rule in pandas (`"accrual"` or `"enrol"` →
   enrollment). It's free and fast. How good is it?
3. Then the AI version, with structured output and a short reason for each label.
4. Hand-label 100 as the answer key, and compare the two with a **confusion matrix** (a
   table of what each method said against the truth).
5. Read the disagreements. Where does the keyword rule fail? Where does the AI
   overthink?

**You'll end with:** a chart of why trials stop, by phase and by industry vs. academic
sponsor, plus an honest comparison of rules vs. AI.

**What you're really learning:** always build the dumb version first. Sometimes it's good
enough, and when it isn't, it tells you exactly what the AI has to beat.

---

## A3. Ask the label 💊

**The question:** can an AI answer questions about approved drugs _and show you where in
the label each answer came from_?

FDA drug labels are free through openFDA, split into sections (indications, mechanism of
action, warnings, clinical studies). Pick a drug class, e.g. the SGLT2 inhibitors.

**What to build:**

1. Download the labels for 5–10 drugs.
2. **Retrieval:** for a question ("Which of these carry a warning about ketoacidosis?"),
   pick the label sections that matter and send only those to the model.
3. Turn on **citations** (`citations: {"enabled": True}` on each document you send), so
   every sentence in the answer points to the exact label text it came from.
4. Write 20 questions with known answers (you can look them up yourself) and check: is
   each answer right, and does the quoted text actually support it?

**You'll end with:** a small question-answering tool over drug labels, and a scorecard of
how often it was right and how often its citations held up.

**What you're really learning:** retrieval-augmented generation (RAG), the most common
way companies use AI on their own documents, and how to catch an answer that sounds right
but isn't supported.

**Be careful:** this is a learning tool, not medical information. Say so on anything you
publish.

---

## A4. Literature scout 📚

**The question:** what do the last few hundred papers on a topic actually report?

Pick a topic you know deeply (your thesis area is ideal, because you can judge the
answers). PubMed's free API returns abstracts: "cardiac fibroblast activation" alone
matches over 11,000 papers.

**What to build:**

1. Download 200–500 recent abstracts.
2. For each, extract structured facts: model system (cell line, mouse, human tissue),
   target or pathway, intervention, direction of effect, sample size if stated.
3. Run it as a **batch job** (the Message Batches API): you send everything at once, get
   results within hours, and pay half price.
4. Check 30 extractions against the abstracts yourself. Where does it invent details
   that aren't there?
5. Turn the table into a picture of the field: which targets are rising, which model
   systems dominate.

**You'll end with:** a structured table of the literature on your topic, a chart of the
trends, and a measured error rate.

**What you're really learning:** extraction at scale, batch processing, and the specific
way LLMs fail on scientific text (confident details that aren't in the source).

**Be polite to PubMed:** at most 3 requests per second without an NCBI key.

---

## A5. Landscape agent 🤖

**The question:** can the AI do the lookups itself?

Up to now, _your_ code decided what to download. Here you give the model **tools**
(small Python functions, e.g. `search_trials(condition)`, `get_label(drug)`,
`search_pubmed(query)`) and let it decide which to call to answer a question like
_"What's in late-stage development for HFpEF, and how do those mechanisms compare with
what's already approved?"_

**What to build:**

1. Wrap the download code from A1–A4 as tools. The SDK's **tool runner** (the
   `@beta_tool` decorator) handles the back-and-forth loop for you.
2. Log every tool call, so you can see the model's research path.
3. Write a **rubric** (5–8 checkable criteria: cites trial IDs, states phases correctly,
   doesn't invent drugs, ...) and grade 10 answers against it, first by hand, then try
   having a second model grade them and compare its grades with yours.
4. Optional: put the saved answers and the A1 landscape into a Streamlit page, like the
   Neuron Explorer.

**You'll end with:** a research assistant for drug landscapes, a log of how it works,
and a grading rubric with results.

**What you're really learning:** agents, and the hard part of agents, which is knowing
whether they did a good job.

---

## The data (checked working)

| Dataset                  | Get it                                                                                                                                                                                                          |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| HFpEF drug trials (JSON) | `https://clinicaltrials.gov/api/v2/studies?query.cond=%22heart%20failure%20with%20preserved%20ejection%20fraction%22&query.intr=drug&pageSize=1000`                                                             |
| Cardiac fibrosis trials  | `https://clinicaltrials.gov/api/v2/studies?query.cond=%22cardiac%20fibrosis%22%20OR%20%22myocardial%20fibrosis%22&pageSize=1000`                                                                                |
| Terminated drug trials   | `https://clinicaltrials.gov/api/v2/studies?query.intr=drug&filter.overallStatus=TERMINATED&pageSize=1000&fields=NCTId,Phase,LeadSponsorClass,WhyStopped,Condition,InterventionName` (page with `nextPageToken`) |
| FDA drug labels          | `https://api.fda.gov/drug/label.json?search=openfda.generic_name:"empagliflozin"&limit=5`                                                                                                                       |
| PubMed search (IDs)      | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cardiac+fibroblast+activation&retmode=json&retmax=200`                                                                               |
| PubMed abstracts         | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=<comma-separated IDs>&rettype=abstract&retmode=xml`                                                                                     |

All of it is public domain or free to use. Save downloads to `data-science/data/` through
`get_data.py`, as in the pandas track.

## Rules for AI results (the AI helper follows these too)

- **No accuracy number, no conclusion.** Every project has a hand-labelled answer key.
- **Keep the answer key separate** from the examples you put in the prompt, or the score
  is meaningless.
- **Report the mistakes,** not just the score. Show three examples of what went wrong.
- **The source wins.** If the AI's answer and the source text disagree, the source is
  right.
- **Save the prompt with the results.** Change the prompt, rerun the score.
- **Learning, not medical advice.** Never use these tools for health decisions.
