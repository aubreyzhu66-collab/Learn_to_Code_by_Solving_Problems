# P24 Longest Scarf

Source: https://dmoj.ca/problem/dmopc20c2p2

## Course interface

```python
def longest_scarf(colors: list[int], requests: list[tuple[int, int]]) -> int:
    ...
```

Longest contiguous segment whose first and last colors match a request; length inclusive, return 0 if none. n,m up to 100000.

Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P24`. For judge submissions, adapt input/output separately under a main guard.
