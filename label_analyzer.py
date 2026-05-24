from dataclasses import dataclass, field
from typing import List, Optional, Tuple
import re

SAFE_KEYWORDS = {
    "aloe",
    "glycerin",
    "shea",
    "ceramide",
    "hyaluronic",
    "niacinamide",
    "vitamin e",
    "vitamin c",
    "squalane",
    "jojoba",
    "panthenol",
    "green tea",
    "shea butter",
    "coconut oil",
}

CAUTION_KEYWORDS = {
    "fragrance",
    "parfum",
    "alcohol",
    "phenoxyethanol",
    "retinol",
    "acid",
    "benzoyl peroxide",
    "salicylic",
    "glycolic",
    "lactic",
    "oxybenzone",
    "octinoxate",
    "hydroquinone",
    "sulfate",
    "sls",
    "sles",
}

HIGH_RISK_KEYWORDS = {
    "formaldehyde",
    "paraben",
    "phthalate",
    "triclosan",
    "mercury",
    "lead",
    "arsenic",
    "hydroquinone",
    "talc",
    "dmdm hydantoin",
    "methylisothiazolinone",
    "quaternium-15",
}

CATEGORY_SCORES = {
    "Safe": 2,
    "Caution": 1,
    "High Risk": 0,
}

@dataclass
class IngredientClassification:
    name: str
    category: str
    score: int
    note: Optional[str] = None

@dataclass
class LabelAnalysisResult:
    ingredients: List[IngredientClassification] = field(default_factory=list)
    safety_score: float = 0.0
    overall_recommendation: str = ""
    source_text: str = ""


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def extract_ingredients(text: str) -> List[str]:
    text = text.strip()
    if not text:
        return []

    text = re.sub(r"\band\b", ",", text, flags=re.IGNORECASE)
    text = text.replace("/", ",")
    parts = re.split(r"[\n,;]+", text)
    ingredients = []
    for part in parts:
        cleaned = part.strip()
        if not cleaned:
            continue
        cleaned = re.sub(r"^ingredients?[:\s]*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\(.*?\)", "", cleaned).strip()
        if cleaned:
            ingredients.append(cleaned)
    return ingredients


def classify_ingredient(name: str) -> IngredientClassification:
    normalized = normalize_text(name)
    category = "Safe"
    note = "Looks like a generally safe ingredient."

    if any(keyword in normalized for keyword in HIGH_RISK_KEYWORDS):
        category = "High Risk"
        note = "Contains ingredients that may have health or safety concerns."
    elif any(keyword in normalized for keyword in CAUTION_KEYWORDS):
        category = "Caution"
        note = "This ingredient may irritate sensitive skin or require patch testing."
    else:
        if any(keyword in normalized for keyword in SAFE_KEYWORDS):
            category = "Safe"
        else:
            category = "Caution"
            note = "Ingredient is not recognized as clearly safe and may require review."

    return IngredientClassification(name=name, category=category, score=CATEGORY_SCORES[category], note=note)


def compute_overall_score(ingredients: List[IngredientClassification]) -> float:
    if not ingredients:
        return 0.0
    total = sum(item.score for item in ingredients)
    return round(total / (2 * len(ingredients)) * 100, 1)


def overall_recommendation(score: float) -> str:
    if score >= 80:
        return "This label appears generally safe."
    if score >= 50:
        return "Use with caution and review the ingredients for your skin type."
    return "This product may be risky; consider avoiding it or checking with a dermatologist."


def analyze_label_text(text: str) -> LabelAnalysisResult:
    ingredients = extract_ingredients(text)
    classifications = [classify_ingredient(item) for item in ingredients]
    score = compute_overall_score(classifications)
    recommendation = overall_recommendation(score)
    return LabelAnalysisResult(
        ingredients=classifications,
        safety_score=score,
        overall_recommendation=recommendation,
        source_text=text.strip(),
    )


def ocr_extract_text(image_path: str) -> str:
    try:
        from PIL import Image
    except ImportError as exc:
        raise ImportError("Pillow is required for image processing. Install it with 'pip install pillow'.") from exc

    try:
        import pytesseract
    except ImportError as exc:
        raise ImportError("pytesseract is required for OCR. Install it with 'pip install pytesseract'.") from exc

    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    if not text.strip():
        raise ValueError(f"OCR did not recognize text in image: {image_path}")
    return text


def analyze_label_image(image_path: str) -> LabelAnalysisResult:
    text = ocr_extract_text(image_path)
    return analyze_label_text(text)
