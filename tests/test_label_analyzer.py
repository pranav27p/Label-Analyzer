import unittest

from label_analyzer import analyze_label_text, extract_ingredients, classify_ingredient


class TestLabelAnalyzer(unittest.TestCase):
    def test_extract_ingredients_basic(self):
        text = "Ingredients: Water, Aloe Vera, Fragrance, Paraben"
        expected = ["Water", "Aloe Vera", "Fragrance", "Paraben"]
        self.assertEqual(extract_ingredients(text), expected)

    def test_classify_ingredient_safe(self):
        result = classify_ingredient("Aloe Vera")
        self.assertEqual(result.category, "Safe")

    def test_classify_ingredient_caution(self):
        result = classify_ingredient("Fragrance")
        self.assertEqual(result.category, "Caution")

    def test_classify_ingredient_high_risk(self):
        result = classify_ingredient("Methylparaben")
        self.assertEqual(result.category, "High Risk")

    def test_analyze_label_text(self):
        text = "Water, Glycerin, Phenoxyethanol"
        result = analyze_label_text(text)
        self.assertEqual(len(result.ingredients), 3)
        self.assertTrue(result.safety_score <= 100)
        self.assertIsInstance(result.overall_recommendation, str)
        self.assertGreater(len(result.overall_recommendation), 0)


if __name__ == "__main__":
    unittest.main()
