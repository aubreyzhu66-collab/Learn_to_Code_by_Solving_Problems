# P08 Slot Machines
#
# Source: https://dmoj.ca/problem/ccc00s1
#
# Course interface
#
# ```python
# def slot_machines(quarters: int, first: int, second: int, third: int) -> int:
#     ...
# ```
#
# Return number of plays until broke, starting at machine 1; payouts 30/60/9 every 35/100/10 plays. Initial counts 0–34/99/9; quarters 1–1000.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P08`. For judge submissions, adapt input/output separately under a main guard.

"""Slot Machines — implement independently."""


def slot_machines(quarters: int, first: int, second: int, third: int) -> int:
    """Return number of plays until broke, starting at machine 1; payouts 30/60/9 every 35/100/10 plays. Initial counts 0–34/99/9; quarters 1–1000."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
