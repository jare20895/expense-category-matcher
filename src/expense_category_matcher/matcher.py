"""Core matcher: keyword rules, confidence scoring, multi-category support."""

from __future__ import annotations

from pydantic import BaseModel

DEFAULT_RULES = {
    "Travel": {"keywords": [
        "flight", "hotel", "airbnb", "uber", "lyft", "taxi", "train",
        "rental car", "airfare",
    ]},
    "Meals": {"keywords": [
        "restaurant", "lunch", "dinner", "doordash", "ubereats",
        "grubhub", "cafe", "coffee",
    ]},
    "Software": {"keywords": [
        "aws", "slack", "github", "notion", "figma", "zoom",
        "subscription", "saas",
    ]},
    "Office": {"keywords": [
        "staples", "printer", "desk", "monitor", "chair", "office depot",
    ]},
    "Marketing": {"keywords": [
        "facebook ads", "google ads", "linkedin ads", "mailchimp", "hubspot",
    ]},
    "Legal": {"keywords": [
        "law firm", "attorney", "legal", "incorporation", "patent",
    ]},
    "Contractors": {"keywords": [
        "freelancer", "contractor", "upwork", "fiverr", "consulting",
    ]},
    "Utilities": {"keywords": [
        "electric", "water", "internet", "phone bill", "utilities",
    ]},
}


class MatchResult(BaseModel):
    category: str
    confidence: float
    matched_keywords: list[str]


class CategoryMatcher:
    def __init__(self, rules: dict | None = None) -> None:
        self.rules = rules or dict(DEFAULT_RULES)

    def classify(self, description: str) -> list[MatchResult]:
        desc_lower = description.lower()
        results = []
        for cat, config in self.rules.items():
            matched = [kw for kw in config["keywords"] if kw in desc_lower]
            if matched:
                conf = min(
                    len(matched) / max(len(config["keywords"]), 1), 1.0
                )
                results.append(MatchResult(
                    category=cat,
                    confidence=round(conf, 3),
                    matched_keywords=matched,
                ))
        results.sort(key=lambda r: r.confidence, reverse=True)
        return results


def match_expense(description: str) -> list[dict]:
    matcher = CategoryMatcher()
    return [r.model_dump() for r in matcher.classify(description)]
