# Jupyter setup guide

A **notebook** (`.ipynb` file) is a document that mixes explanations with code you can
run, one piece at a time. It's how most data scientists work. This guide gets you from
nothing to running `01-neurons.ipynb`.

**Pick one path.** You can always switch later.

| Path                                    | Install                | Best for                                     |
| --------------------------------------- | ---------------------- | -------------------------------------------- |
| [A. Google Colab](#path-a-google-colab) | Nothing                | Trying it today, any computer                |
| [B. VS Code](#path-b-vs-code)           | uv + VS Code (~10 min) | Working with the AI on your own machine      |
| [C. JupyterLab](#path-c-jupyterlab)     | uv only (~5 min)       | A notebook in your browser, no editor needed |

---

## Notebook basics (read this first)

- A notebook is a list of **cells**. **Markdown cells** are text. **Code cells** are grey
  boxes of Python.
- **Run a cell:** click it and press **Shift + Enter**. The result appears underneath and
  the next cell is selected.
- The number next to a cell, like `[3]`, shows the **order** cells ran in. `[*]` means
  it's still running.
- Cells share memory. If cell 1 creates `df`, cell 5 can use it, **but only after cell 1
  has run**. Opened a notebook fresh? Run from the top.
- The **kernel** is the Python engine running behind the notebook. "Restart the kernel"
  means wipe its memory and start fresh.
- **Stuck or confused? Restart and run all.** It fixes most problems.

| Do this                      | Keys                            |
| ---------------------------- | ------------------------------- |
| Run cell, move to next       | **Shift + Enter**               |
| Run cell, stay put           | **Ctrl + Enter**                |
| Stop editing a cell          | **Esc**                         |
| Add a cell above / below     | **Esc**, then **A** / **B**     |
| Turn a cell into text / code | **Esc**, then **M** / **Y**     |
| Delete a cell                | **Esc**, then **D D** (D twice) |
| Undo deleting a cell         | **Esc**, then **Z**             |

---

## Path A: Google Colab

Colab runs notebooks on Google's computers. You only need a browser and a Google account.

1. Open [`01-neurons.ipynb`](01-neurons.ipynb) on GitHub and click the **Open in Colab**
   badge at the top.
2. Sign in with your Google account.
3. **Save your own copy straight away:** _File → Save a copy in Drive_. Otherwise your
   changes vanish when you close the tab.
4. Run the first code cell. Colab may warn the notebook "was not authored by Google".
   Click **Run anyway** (it's this project's notebook).
5. Work down the notebook with **Shift + Enter**.

**Good to know:** Colab disconnects after a while idle and forgets everything in memory,
including downloaded data. That's fine: _Runtime → Run all_ re-downloads the data and
brings you back to where you were. Your edits are kept if you saved a copy in Drive.

---

## Path B: VS Code

### 1. Install uv (once)

**uv** installs Python and all the packages this project needs, without touching
anything else on your computer. No Anaconda, no `pip`, no `sudo`.

- **Linux / Mac:** in a terminal,

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

  Then **close the terminal and open a new one** (or run `source $HOME/.local/bin/env`).
  Check it worked: `uv --version`.

- **Windows:** in PowerShell,

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

### 2. Install the project's Python packages (once)

```bash
cd data-science
uv sync
```

The first time, this downloads Python 3.13 and the packages (about 430 MB) into a folder
called `.venv` inside `data-science/`. Run it again any time the AI adds a package.

### 3. Open the notebook in VS Code

1. Open the whole project folder in VS Code (_File → Open Folder…_).
2. When VS Code suggests extensions, click **Install all**. You need **Python** and
   **Jupyter** (both by Microsoft).
3. Click `data-science/01-neurons.ipynb`.
4. Click **Select Kernel** (top right) → **Python Environments…** → choose the one whose
   path contains `data-science/.venv`.

   Not in the list? Choose **Enter interpreter path…** and type:
   - Linux / Mac: `data-science/.venv/bin/python`
   - Windows: `data-science\.venv\Scripts\python.exe`

5. Run the first code cell with **Shift + Enter**. You should see `Loaded!`.

VS Code remembers the kernel, so you only do step 4 once per notebook.

---

## Path C: JupyterLab

Do steps 1 and 2 of Path B, then:

```bash
cd data-science
uv run jupyter lab
```

Your browser opens JupyterLab. Double-click `01-neurons.ipynb` in the file list on the
left. When you're done, go back to the terminal and press **Ctrl + C** twice to stop it.

(On a headless server or over SSH, add `--no-browser` and open the link it prints.)

---

## When something goes wrong

| You see                                                   | What it means                                         | Fix                                                                                           |
| --------------------------------------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `uv: command not found`                                   | The terminal hasn't picked up uv yet                  | Open a new terminal, or run `source $HOME/.local/bin/env`                                     |
| `ModuleNotFoundError: No module named 'pandas'`           | The notebook is using the wrong Python                | Select the `data-science/.venv` kernel (Path B, step 3.4). In a terminal: run `uv sync` first |
| `NameError: name 'pd' is not defined` (or `df`, `human`…) | A cell ran before the cell that creates that name     | Run the notebook from the top: _Restart → Run All_                                            |
| A cell stuck on `[*]` for minutes                         | It's waiting (often the data download) or it's frozen | Wait a minute; if still stuck, press the ■ **Interrupt** button, then **Restart**             |
| `URLError`, `HTTPError`, or "connection" errors           | The data download failed                              | Check your internet and run the cell again. Or in a terminal: `uv run python get_data.py`     |
| VS Code: "No kernel" or "Jupyter extension required"      | The extensions aren't installed                       | Install **Python** and **Jupyter** from the Extensions panel, then reload VS Code             |
| VS Code (Linux) can't find `.venv` at all                 | Probably the Flatpak version of VS Code               | Install the `.deb`/`.rpm` version instead (see the main README)                               |
| Charts don't appear                                       | The chart cell didn't finish, or ran out of order     | Make sure the cell ends with `plt.show()`, then _Restart → Run All_                           |
| Colab: everything's gone after a break                    | The Colab session timed out                           | _Runtime → Run all_. Next time, _File → Save a copy in Drive_ first                           |

**Still stuck?** Copy the **whole** error (from the first red line to the last) and paste
it to your AI with: _"What does this mean in plain English, and how do I fix it?"_

## Ask the AI to set it up for you

In Claude Code or Codex, from this project:

```text
Help me run data-science/01-neurons.ipynb. Follow data-science/JUPYTER.md, Path B.
Check whether uv is installed (if not, tell me the command to run myself), run
`uv sync` in data-science/, and tell me exactly what to click in VS Code to select
the .venv kernel. I'm on [Linux / Mac / Windows].
```
