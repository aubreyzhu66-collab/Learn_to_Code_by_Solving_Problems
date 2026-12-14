# P21 Lifeguards
#
# Source: USACO 2018 January Bronze – Lifeguards — https://usaco.org/index.php?page=contests
#
# Course interface
#
# ```python
# def lifeguards(intervals: list[tuple[int, int]]) -> int:
#     ...
# ```
#
# Remove exactly one guard; maximize union length of remaining half-open intervals. 1–100 intervals, distinct endpoints 0–1000. Add lifeguards.in/out adapter.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P21`. For judge submissions, adapt input/output separately under a main guard.

"""Lifeguards — implement independently."""


def lifeguards(intervals: list[tuple[int, int]]) -> int:
    """Remove exactly one guard; maximize union length of remaining half-open intervals. 1–100 intervals, distinct endpoints 0–1000. Add lifeguards.in/out adapter."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
