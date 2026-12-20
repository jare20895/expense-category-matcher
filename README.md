# expense-category-matcher

Rule-based expense description → category matching with confidence scores.

## Quick Start

```python
from expense_category_matcher.matcher import match_expense

results = match_expense("United Airlines flight to SFO")
# [{"category": "Travel", "confidence": 0.125, "matched_keywords": ["flight"]}]
```

## CLI

```bash
catmatch classify "AWS monthly bill and GitHub subscription"
# Software (confidence: 0.5)
# Keywords: aws, github
```

## Default Categories

Travel, Meals, Software, Office, Marketing, Legal, Contractors, Utilities.

Customize via `CategoryMatcher({"category": {"keywords": [...]}})`.

## How It Works

Keyword substring matching on lowercase description. Confidence = matched_keywords / total_keywords_in_category.
