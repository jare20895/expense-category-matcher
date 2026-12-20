"""CLI for expense-category-matcher."""
from __future__ import annotations

import typer
from rich.console import Console

from expense_category_matcher.matcher import match_expense

app = typer.Typer(no_args_is_help=True)
console = Console()

@app.command()
def classify(description: str = typer.Argument(help="Expense description to classify")) -> None:
    results = match_expense(description)
    if results:
        top = results[0]
        console.print(f"[green]{top['category']}[/] (confidence: {top['confidence']})")
        console.print(f"Keywords: {', '.join(top['matched_keywords'])}")
        if len(results) > 1:
            console.print("\nOther matches:")
            for r in results[1:]:
                console.print(f"  {r['category']}: {r['confidence']:.2f}")
    else:
        console.print("[yellow]No category matched[/]")

if __name__ == "__main__":
    app()
