# Label Analyzer

> AI-powered skincare ingredient safety classifier. Upload a product label or paste ingredients — get an instant safety score, per-ingredient breakdown, and recommendations.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![TypeScript](https://img.shields.io/badge/TypeScript-5.0%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Anthropic](https://img.shields.io/badge/Powered%20by-Claude%20AI-blueviolet)

---

## What it does

Label Analyzer uses Claude AI (via the Anthropic API) to:

- Extract ingredient text from product label photos using OCR
- Classify each ingredient as **Safe**, **Caution**, or **High Risk**
- Generate a **safety score** from 0–100
- Provide plain-English **recommendations** tailored to the product

---

## Quickstart

### Prerequisites

- Python 3.9+ or Node.js 18+
- An [Anthropic API key](https://console.anthropic.com/)

### Python

```bash
git clone https://github.com/pranav27p/Label-Analyzer.git
cd Label-Analyzer

python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env

python label_analyzer.py --text "Water, Glycerin, Niacinamide, Parabens, Fragrance"
```

### TypeScript

```bash
npm install

cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env

npx ts-node label_analyzer.ts --text "Water, Glycerin, Niacinamide, Parabens, Fragrance"
```

---

## Usage

```
# Analyze from plain text
python label_analyzer.py --text "<ingredient list>"

# Analyze from a label photo (JPG, PNG, WEBP)
python label_analyzer.py --image path/to/label.jpg

# Interactive REPL mode
python label_analyzer.py --interactive

# Output raw JSON
python label_analyzer.py --text "..." --json
```

All flags work identically with `npx ts-node label_analyzer.ts`.

---

## Example output

```
────────────────────────────────────────────────────
  Daily Moisturizer
────────────────────────────────────────────────────
  Safety score   ████████████░░░░░░░░░░░░░░░░░░ 55/100
  Verdict        ⚠ High Risk
  2 high-risk and 1 caution ingredient(s) found
────────────────────────────────────────────────────
  Ingredient breakdown

  ● Water                            [Safe]
    Solvent base, universally safe
  ● Glycerin                         [Safe]
    Moisturizer, well-tolerated by all skin types
  ● Niacinamide                      [Safe]
    Brightening agent, low irritation risk
  ● Methylparaben                    [High Risk]
    Endocrine disruptor, avoid where possible
  ● Oxybenzone                       [High Risk]
    UV filter linked to hormonal disruption
  ● Fragrance                        [Caution]
    Common allergen, may irritate sensitive skin
────────────────────────────────────────────────────
  ✓ 3 safe  △ 1 caution  ⚠ 2 high risk
────────────────────────────────────────────────────
  Recommendations

  This product contains parabens and oxybenzone,
  which are best avoided by those with sensitive
  skin or hormonal concerns. Consider fragrance-
  free alternatives with a cleaner ingredient list.
────────────────────────────────────────────────────
```

---

## Project structure

```
Label-Analyzer/
├── label_analyzer.py      # Python CLI implementation
├── label_analyzer.ts      # TypeScript CLI implementation
├── requirements.txt       # Python dependencies
├── package.json           # Node.js dependencies
├── tsconfig.json          # TypeScript config
├── .env.example           # Environment variable template
└── CONTRIBUTING.md        # Contribution guide
```

---

## Contributing

Contributions are very welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) to get started. Check the [open issues](https://github.com/pranav27p/Label-Analyzer/issues) for tasks that need help.

---

## License

[MIT](LICENSE)
