# Design Spec: expense-category-matcher

## Goal
Build a Python library and CLI that maps raw transaction descriptions to likely categories using deterministic rules plus optional fuzzy matching.

## Target User
- Small business operators
- Finance ops
- People cleaning bank-export CSV files

## V1 Scope
- Read CSV rows with merchant or description fields
- Apply rule-based category mapping
- Support user-defined rules file
- Emit category plus confidence label

## Non-Goals
- No ML service
- No bank integration
- No personal-finance dashboard

## Recommended Stack
- Python 3.12+
- Standard library CSV, JSON, and regex
- Optional `rapidfuzz` if fuzzy matching is worth the dependency

## Inputs
- Transaction description
- Optional amount
- Optional account name
- YAML or JSON rules file

## Outputs
- Original row plus category
- Match source: exact, regex, fuzzy, or fallback
- Optional unmatched report

## Testing Focus
- Rule precedence
- Fallback behavior
- Stable output for repeated descriptions
- Safe handling of blank or malformed rows
