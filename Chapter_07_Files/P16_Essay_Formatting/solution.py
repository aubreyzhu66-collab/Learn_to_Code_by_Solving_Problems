# P16 Essay Formatting
#
# Source: USACO 2020 January Bronze – Word Processor — https://usaco.org/index.php?page=contests
#
# Course interface
#
# ```python
# def essay_formatting(words: list[str], limit: int) -> list[str]:
#     ...
# ```
#
# Greedy wrap: character limit excludes spaces. 1–100 words, each length <= limit (1–80). Return lines without trailing spaces. Add a main-guard adapter for word.in / word.out.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P16`. For judge submissions, adapt input/output separately under a main guard.

"""Essay Formatting — implement independently."""


def essay_formatting(words: list[str], limit: int) -> list[str]:
    """Greedy wrap: character limit excludes spaces. 1–100 words, each length <= limit (1–80). Return lines without trailing spaces. Add a main-guard adapter for word.in / word.out."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
