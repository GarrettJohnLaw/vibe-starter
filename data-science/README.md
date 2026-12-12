# Data science track: drug development with real data

Learn **pandas**, Python's spreadsheet-on-steroids library, by answering real questions
about neuroscience and drug development. Every dataset here is public, free, and used by
working scientists.

The track follows the shape of Codecademy's
[Learn Data Analysis with Pandas](https://www.codecademy.com/learn/data-processing-pandas):
**basics → aggregates → multiple tables**, one real project each. Do the Codecademy
lessons alongside if you like; these projects are where you use what you learn.

> **Don't want to set anything up yet?** Copy a prompt from [`PROMPTS.md`](PROMPTS.md)
> into ChatGPT and follow along in Google Colab, a free notebook that runs in your browser.

> **Already know the science and want to learn AI?** See
> **[`AI-PROJECTS.md`](AI-PROJECTS.md)**: five projects that use Claude on clinical-trial,
> FDA-label and PubMed data, each with a way to measure how accurate the AI was.

---

## 🧠 Neuron Explorer (live dashboard)

**Try it:** <https://garrettjohnlaw.github.io/vibe-starter/explorer/>. Your own copy of
this project publishes it at `https://<your-username>.github.io/<project-name>/explorer/`.

An interactive dashboard for the Allen neurons: filter by condition, species, cell type,
brain area and layer; compare groups (with automatic warnings when a group has too few
donors); plot any two measurements against each other; and inspect a single neuron with
its electrical trace, shape, and how it ranks.

It's an example of where the notebook skills lead: the same pandas code, turned into an
app someone else can use. The files:

| File                 | What it does                                                                                                                   |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `neuron_explorer.py` | The dashboard (built with [Streamlit](https://streamlit.io))                                                                   |
| `neurons.py`         | Loading, tidying and summarizing the data (tested in `tests/`)                                                                 |
| `web/index.html`     | Runs the dashboard in the browser with [stlite](https://github.com/whitphx/stlite), so GitHub Pages can host it with no server |

**Run it on your computer** (after `uv sync`, see [JUPYTER.md](JUPYTER.md)):

```bash
cd data-science
uv run streamlit run neuron_explorer.py
```

Your browser opens it at <http://localhost:8501>. Edit `neuron_explorer.py`, save, and the
page offers to rerun. Press **Ctrl + C** in the terminal to stop.

**Test it:** `uv run pytest` (runs the data tests and clicks through the dashboard).

**Good to know:** the live version runs Python inside your browser, so the first visit takes
10–40 seconds to start. Each visitor downloads the data straight from the Allen Institute;
this repo never stores a copy.

---

## The projects

### 1. Neurons from the operating room 🧠 → [`01-neurons.ipynb`](01-neurons.ipynb) ✅

_Pandas basics: loading, exploring, filtering, charts_

The [Allen Cell Types Database](https://celltypes.brain-map.org) has detailed
measurements of **2,333 real neurons**: 1,920 from mice and 413 from people. The human
neurons come from tissue removed during brain surgery, mostly for **epilepsy** (350
cells) and some for **tumors** (63 cells). Each row is one neuron: where it was in the
brain, its shape, and how it fires electrically.

Questions to answer:

- How many neurons per species? Per brain region?
- Do human neurons fire differently from mouse neurons? (`ef__avg_firing_rate`,
  `ef__vrest` = resting voltage, `ef__threshold_i_long_square` = how much current it
  takes to make it fire)
- Are neurons from epilepsy patients more excitable than those from tumor patients?
- Spiny vs. aspiny neurons (`tag__dendrite_type`): how different are they?

**Why it matters for drugs:** many anti-seizure medicines work by making neurons
_harder to fire_. These measurements are the properties those drugs act on.

**Be honest:** only 63 tumor cells, from a handful of patients, so any difference is a
_lead_, not a finding. Saying this clearly is what scientists do.

### 2. The drug development funnel ⚗️

_Aggregates: `groupby`, `value_counts`, pivot tables_

[ClinicalTrials.gov](https://clinicaltrials.gov) lists over 230,000 interventional drug
studies worldwide. Most drugs that enter Phase 1 never reach approval. Where do they fall
out, and why?

- How many trials are in each phase? How many were stopped early?
- What fraction is terminated in Phase 1 vs. 2 vs. 3?
- The `WhyStopped` field is free text. Group the reasons: enrollment, efficacy, safety,
  business decision.
- Industry vs. university (`LeadSponsorClass`): who runs which phases?
- Pick a disease area (epilepsy, Alzheimer's, oncology) and compare.

### 3. From first trial to FDA approval 💊

_Multiple tables: `merge`, cleaning messy names, dates_

The FDA's [Drugs@FDA](https://open.fda.gov/apis/drug/drugsfda/) data includes **1,785
new molecular entities** ("Type 1": genuinely new drugs, not new versions of old ones).
Join them to their clinical trials.

- Approvals per year: is the rate going up?
- Which companies get the most new drugs approved?
- For a set of drugs, how many years from the first trial to approval?
- The real-world lesson: names don't match across datasets ("PFIZER INC" vs. "Pfizer").
  Cleaning is most of the job.

### Bonus: Side-effect detective 🔍

_Aggregates + charts + careful thinking_

The FDA's adverse event reports
([FAERS](https://open.fda.gov/apis/drug/event/)) record side effects reported by doctors
and patients. Compare the top reactions within a drug class: GLP-1 drugs (semaglutide,
tirzepatide), statins, or SSRIs.

**Key lesson:** a _report count_ is not a _rate_. Popular drugs get more reports; scary
news drives reporting. Learning why you can't conclude "drug A is more dangerous than
drug B" from this data is the point.

### Capstone: The epilepsy pipeline 🧩

_Everything together, written up as a short report_

Combine epilepsy drug trials from ClinicalTrials.gov with the Allen epilepsy-patient
neurons. Which drug mechanisms are being tested, how far do they get, and what do the
neurons tell you about the target? Finish with a 1-page summary with 3 charts that you
could show someone in the industry.

---

## The data (all verified working)

| Dataset                                      | Get it                                                                                                                                                                                                                                                    | License                                                                                     |
| -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| Allen Cell Types (CSV)                       | `https://api.brain-map.org/api/v2/data/query.csv?criteria=model::ApiCellTypesSpecimenDetail,rma::options%5Bnum_rows$eqall%5D`                                                                                                                             | [Allen terms](https://alleninstitute.org/terms-of-use/): free for research, cite the source |
| ClinicalTrials.gov (CSV)                     | `https://clinicaltrials.gov/api/v2/studies?format=csv&query.cond=epilepsy&query.intr=drug&pageSize=1000`                                                                                                                                                  | Public domain                                                                               |
| ClinicalTrials.gov (JSON, incl. why stopped) | `https://clinicaltrials.gov/api/v2/studies?query.cond=epilepsy&query.intr=drug&pageSize=1000&fields=NCTId,BriefTitle,Phase,OverallStatus,WhyStopped,LeadSponsorName,LeadSponsorClass,StartDate,CompletionDate,EnrollmentCount,InterventionName,Condition` | Public domain                                                                               |
| FDA new drug approvals (JSON)                | `https://api.fda.gov/drug/drugsfda.json?search=submissions.submission_class_code:"TYPE%201"+AND+submissions.submission_type:"ORIG"&limit=1000`                                                                                                            | Public domain (CC0)                                                                         |
| FDA side-effect counts (JSON)                | `https://api.fda.gov/drug/event.json?search=patient.drug.openfda.generic_name:"semaglutide"&count=patient.reaction.reactionmeddrapt.exact&limit=20`                                                                                                       | Public domain (CC0)                                                                         |

Notes:

- ClinicalTrials.gov returns up to 1,000 studies per request. For more, follow the
  `nextPageToken` in the JSON response. The CSV export has no "why stopped" column, so use
  the JSON link for Project 2.
- openFDA allows 1,000 results per request (use `&skip=1000` for the next page) and about
  1,000 requests a day without a key.
- Downloaded data goes in `data-science/data/`, which git ignores. Keep the download
  code in a script so anyone can re-create it. Allen asks to be cited: _"Allen Institute
  for Brain Science. Allen Cell Types Database. celltypes.brain-map.org"_.

## Start here

**Project 1 is ready:** [`01-neurons.ipynb`](01-neurons.ipynb). New to notebooks? The
**[Jupyter setup guide](JUPYTER.md)** walks through every step, for Linux, Mac and
Windows, and has fixes for common problems. The short version:

**A. In your browser (nothing to install).** Open the notebook on GitHub and click
**Open in Colab** at the top. Sign in with a Google account, then press **Shift + Enter**
on each cell. For a tutor alongside, paste the ChatGPT prompt from
[`PROMPTS.md`](PROMPTS.md) into ChatGPT.

**B. On your computer.**

1. Install **uv**, which installs and manages Python for you: follow
   <https://docs.astral.sh/uv/getting-started/installation/>.
2. In the terminal:

   ```bash
   cd data-science
   uv sync
   ```

3. Open `01-neurons.ipynb` in VS Code (install the **Jupyter** extension if it asks). Click
   **Select Kernel** in the top right and choose the one in `.venv`. Or run
   `uv run jupyter lab` to open it in your browser instead.

Projects 2 and onwards don't exist yet: ask your AI to build each one when you've finished
the last (prompt in [`PROMPTS.md`](PROMPTS.md)).

**Checks:** `uv run pytest --nbmake *.ipynb` runs every notebook top to bottom, and GitHub
does the same on every upload.

## Rules of good science (the AI follows these too)

- **Correlation isn't causation.** Say "is associated with", not "causes".
- **Always report how many.** "Epilepsy neurons fired faster (n = 350 vs. 63 cells, from
  N patients)".
- **Look before you conclude.** Check missing values and odd numbers before averaging.
- **This is learning, not medical advice.** Never use these results to make health
  decisions. openFDA says the same.
