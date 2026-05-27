# PreCalc GlitchLab

A local-first Streamlit web app for precalculus help with a vaporwave/glitchcore math-lab aesthetic.

## What it does

PreCalc GlitchLab is a student-focused helper app that combines:

- equation solving
- step-by-step explanations
- graphing
- formula lookup
- practice problems
- notebook/history storage
- calculator tools
- Explain Like I'm 13 mode

It is designed to help you learn, not just copy final answers.

## Project structure

```text
precalc_glitchlab/
├── app.py
├── requirements.txt
├── README.md
└── glitchlab/
    ├── __init__.py
    ├── parser.py
    ├── solver.py
    ├── grapher.py
    ├── formulas.py
    ├── practice.py
    ├── storage.py
    ├── toolbox.py
    └── ui.py
```

## Installation

Create a virtual environment first if you want a clean setup:

```bash
python -m venv .venv
```

Activate it.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run app.py
```

## Required packages

- streamlit
- sympy
- plotly
- numpy
- pandas

## Local data

The app creates a local SQLite database file called:

```text
glitchlab_data.db
```

That file stores saved history, notes, favorite formulas, and practice progress.

## Known limitations

- Casual math parsing helps with things like `x^2` and `5x`, but it will not understand every handwritten style.
- Some trig equations need more advanced general-solution handling.
- Domain/range detection can fail for complicated expressions.
- Graph discontinuity/asymptote detection is approximate.
- This is a version 1 study helper, not a complete CAS like Wolfram Alpha.

## Recommended next upgrades

1. Interactive unit circle page.
2. Boss battle quiz mode.
3. Better completing-the-square explanations.
4. Conic graphing dashboard.
5. Spaced repetition review mode.
6. Markdown note editor.
7. Graph screenshot export.
8. Formula command palette.
