"""Tests for expense-category-matcher."""
from expense_category_matcher.matcher import CategoryMatcher, match_expense


class TestMatcher:
    def test_matches_travel(self):
        results = match_expense("United Airlines flight to SFO")
        assert any(r["category"] == "Travel" for r in results)

    def test_matches_software(self):
        matcher = CategoryMatcher()
        results = matcher.classify("AWS monthly bill and GitHub subscription")
        assert any(r.category == "Software" for r in results)

    def test_confidence_between_0_and_1(self):
        results = match_expense("hotel in New York")
        assert results
        assert 0 <= results[0]["confidence"] <= 1

    def test_no_match(self):
        results = match_expense("miscellaneous item")
        assert results == []

    def test_multi_match_ordered_by_confidence(self):
        results = match_expense("lunch at restaurant then uber home")
        assert len(results) >= 1
        if len(results) > 1:
            assert results[0]["confidence"] >= results[1]["confidence"]

    def test_custom_rules(self):
        matcher = CategoryMatcher({"Pets": {"keywords": ["cat", "dog", "vet"]}})
        results = matcher.classify("vet visit for dog")
        assert results[0].category == "Pets"
