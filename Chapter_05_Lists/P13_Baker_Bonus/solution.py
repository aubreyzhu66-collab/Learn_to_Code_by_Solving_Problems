# P13 Baker Bonus
#
# Source: https://dmoj.ca/problem/ecoo17r3p1
#
# Course interface
#
# ```python
# def baker_bonus(sales: list[list[int]]) -> int:
#     ...
# ```
#
# One case, rows=days (2–4745), columns=franchisees (4–130); sales 1–13000. For every row and column whose sum is divisible by 13, add sum/13. Return total.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P13`. For judge submissions, adapt input/output separately under a main guard.

"""Baker Bonus — implement independently."""


def baker_bonus(sales: list[list[int]]) -> int:
    """One case, rows=days (2–4745), columns=franchisees (4–130); sales 1–13000. For every row and column whose sum is divisible by 13, add sum/13. Return total."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
