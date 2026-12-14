# P12 School Trip
#
# Source: https://dmoj.ca/problem/ecoo17r1p1
#
# Course interface
#
# ```python
# def school_trip(cost: int, proportions: list[float], students: int) -> str:
#     ...
# ```
#
# One case. Year prices 12,10,7,5; floor each year count and allocate remainder to uniquely largest year; half revenue available. Return YES if more money needed, otherwise NO. Cost 50–50000; students 4–2000.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P12`. For judge submissions, adapt input/output separately under a main guard.

"""School Trip — implement independently."""


def school_trip(cost: int, proportions: list[float], students: int) -> str:
    """One case. Year prices 12,10,7,5; floor each year count and allocate remainder to uniquely largest year; half revenue available. Return YES if more money needed, otherwise NO. Cost 50–50000; students 4–2000."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
