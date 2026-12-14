# P25 Ribbon Painting
#
# Source: https://dmoj.ca/problem/dmopc17c4p1
#
# Course interface
#
# ```python
# def ribbon_painting(n: int, strokes: list[tuple[int, int]]) -> tuple[int, int]:
#     ...
# ```
#
# Each stroke paints half-open [start,end) blue. Return (purple units, blue units). n and number of strokes 1–100000.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P25`. For judge submissions, adapt input/output separately under a main guard.

"""Ribbon Painting — implement independently."""


def ribbon_painting(n: int, strokes: list[tuple[int, int]]) -> tuple[int, int]:
    """Each stroke paints half-open [start,end) blue. Return (purple units, blue units). n and number of strokes 1–100000."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
