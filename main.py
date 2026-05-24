import argparse
import json
import sys
from pathlib import Path

from label_analyzer import analyze_label_image, analyze_label_text, LabelAnalysisResult


def print_analysis(result: LabelAnalysisResult) -> None:
    print("\n=== Label Analyzer Result ===\n")
    print(f"Safety score: {result.safety_score}%")
    print(f"Overall recommendation: {result.overall_recommendation}\n")
    print("Ingredient classification:")
    for ingredient in result.ingredients:
        print(f"- {ingredient.name}: {ingredient.category} ({ingredient.score}/2)")
        print(f"  Note: {ingredient.note}")
    print()


def save_json(result: LabelAnalysisResult, path: Path) -> None:
    data = {
        "safety_score": result.safety_score,
        "overall_recommendation": result.overall_recommendation,
        "ingredients": [
            {
                "name": item.name,
                "category": item.category,
                "score": item.score,
                "note": item.note,
            }
            for item in result.ingredients
        ],
        "source_text": result.source_text,
    }
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved analysis to {path}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Label Analyzer: extract and classify product label ingredients."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Ingredient text to analyze.")
    group.add_argument("--image", help="Path to a product label image for OCR.")
    parser.add_argument(
        "--output",
        help="Optional output JSON file to save the analysis.",
        default=None,
    )

    args = parser.parse_args()

    try:
        if args.text:
            result = analyze_label_text(args.text)
        else:
            result = analyze_label_image(args.image)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print_analysis(result)
    if args.output:
        save_json(result, Path(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
