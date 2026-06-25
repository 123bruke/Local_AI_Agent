"""
utils/printer.py
─────────────────
Pretty-print helpers for console output.
"""


def print_section(title: str, content: str):
    """Print a section with a bordered header."""
    border = "=" * 60
    print(f"\n{border}")
    print(f"  {title}")
    print(border)
    print(content)
    print()
