# P09 Song Playlist
#
# Source: https://dmoj.ca/problem/ccc08j2
#
# Course interface
#
# ```python
# def song_playlist(presses: list[tuple[int, int]]) -> str:
#     ...
# ```
#
# Start A B C D E. Button 1 moves first to end; 2 last to front; 3 swaps first two; 4 stops. Each pair is (button, repetitions); ends (4,1). Return space-separated order.
#
# Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P09`. For judge submissions, adapt input/output separately under a main guard.

"""Song Playlist — implement independently."""


def song_playlist(presses: list[tuple[int, int]]) -> str:
    """Start A B C D E. Button 1 moves first to end; 2 last to front; 3 swaps first two; 4 stops. Each pair is (button, repetitions); ends (4,1). Return space-separated order."""
    raise NotImplementedError("Implement your solution independently")


def get_name() -> str:  # pragma: no cover
    """Return your name in a private repository, or your assigned alias."""
    return ""  # TODO: fill in your name or assigned alias
