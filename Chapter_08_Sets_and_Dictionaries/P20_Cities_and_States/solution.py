# P20 Cities and States
#
# Source: USACO 2016 December Silver – Cities and States — https://usaco.org/index.php?page=contests
#
# Course interface
#
# ```python
# def cities_and_states(cities: list[tuple[str, str]]) -> int:
#     ...
# ```
#
# Each pair is uppercase city name and state code. Count unordered reciprocal city-prefix/state pairs in different states; up to 200000 cities. Add citystate.in/out adapter.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P20`. For judge submissions, adapt input/output separately under a main guard.

"""Cities and States — implement independently."""


def cities_and_states(cities: list[tuple[str, str]]) -> int:
    """Each pair is uppercase city name and state code. Count unordered reciprocal city-prefix/state pairs in different states; up to 200000 cities. Add citystate.in/out adapter."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
