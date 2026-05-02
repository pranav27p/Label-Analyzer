# Contributing to Label Analyzer

Thank you for taking the time to contribute! This document walks you through everything you need to get started.

---

## Table of contents

- [Getting started](#getting-started)
- [Project structure](#project-structure)
- [Setting up locally](#setting-up-locally)
- [Running the analyzer](#running-the-analyzer)
- [How to contribute](#how-to-contribute)
- [Pull request guidelines](#pull-request-guidelines)
- [Code style](#code-style)
- [Reporting issues](#reporting-issues)

---

## Getting started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/Label-Analyzer.git
   cd Label-Analyzer
   ```
3. **Add the upstream remote** so you can keep your fork in sync:
   ```bash
   git remote add upstream https://github.com/pranav27p/Label-Analyzer.git
   ```

---

## Project structure

```
Label-Analyzer/
├── label_analyzer.py      # Python CLI implementation
├── label_analyzer.ts      # TypeScript CLI implementation
├── requirements.txt       # Python dependencies
├── package.json           # Node.js / TypeScript dependencies
├── tsconfig.json          # TypeScript compiler config
├── .env.example           # Environment variable template
├── .gitignore
├── LICENSE
├── README.md
└── CONTRIBUTING.md        # This file
```

---

## Setting up locally

### Python

```bash
# Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Copy the env template and add your API key
cp .env.example .env
# Edit .env and set ANTHROPIC_API_KEY=your_key_here
```

### TypeScript

```bash
npm install

cp .env.example .env
# Edit .env and set ANTHROPIC_API_KEY=your_key_here
```

Get your Anthropic API key at [console.anthropic.com](https://console.anthropic.com/).

---

## Running the analyzer

### Python

```bash
# Analyze from text
python label_analyzer.py --text "Water, Glycerin, Niacinamide, Phenoxyethanol"

# Analyze from a label image
python label_analyzer.py --image path/to/label.jpg

# Interactive REPL mode
python label_analyzer.py --interactive

# Output raw JSON
python label_analyzer.py --text "..." --json
```

### TypeScript

```bash
# Analyze from text
npx ts-node label_analyzer.ts --text "Water, Glycerin, Niacinamide, Phenoxyethanol"

# Analyze from a label image
npx ts-node label_analyzer.ts --image path/to/label.jpg

# Interactive REPL mode
npx ts-node label_analyzer.ts --interactive

# Output raw JSON
npx ts-node label_analyzer.ts --text "..." --json
```

---

## How to contribute

### 1. Pick something to work on

- Check the [open issues](https://github.com/pranav27p/Label-Analyzer/issues) for tasks that need help.
- Look for issues labeled `good first issue` if you're new to the project.
- Feel free to open a new issue to propose a feature or report a bug before starting work.

### 2. Create a branch

Always branch off `main`:

```bash
git checkout main
git pull upstream main
git checkout -b feat/your-feature-name
# or
git checkout -b fix/your-bug-name
```

### 3. Make your changes

- Keep commits focused and atomic.
- Write clear commit messages:
  ```
  feat: add batch ingredient processing mode
  fix: handle missing API key gracefully
  docs: update setup instructions for Windows
  ```

### 4. Push and open a PR

```bash
git push origin feat/your-feature-name
```

Then open a Pull Request against `pranav27p/Label-Analyzer:main` and fill in the PR template.

---

## Pull request guidelines

- **One PR per feature or fix.** Don't bundle unrelated changes.
- **Reference the issue** your PR addresses: `Closes #4`.
- **Describe what you changed** and why in the PR body.
- **Test your changes** before submitting — paste a sample ingredient list and confirm the output looks correct.
- Be responsive to review feedback; maintainers may request changes.

---

## Code style

**Python**
- Follow [PEP 8](https://pep8.org/).
- Use type hints for all function signatures.
- Docstrings on all public functions.

**TypeScript**
- Use strict TypeScript — no `any` types unless unavoidable.
- Prefer `const` over `let`.
- Name interfaces and types in `PascalCase`.

---

## Reporting issues

When filing a bug report, please include:

- A clear title and description of the problem.
- Steps to reproduce the issue.
- The ingredient text or image you used (if applicable).
- Your OS, Python / Node.js version, and package versions.
- The full error message or unexpected output.

Open a new issue at [github.com/pranav27p/Label-Analyzer/issues](https://github.com/pranav27p/Label-Analyzer/issues).

---

Thank you for helping make Label Analyzer better!
