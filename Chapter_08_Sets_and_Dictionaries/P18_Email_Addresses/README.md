# P18 Email Addresses

Source: https://dmoj.ca/problem/ecoo19r2p1

## Course interface

```python
def email_addresses(addresses: list[str]) -> int:
    ...
```

One case. Ignore case everywhere, dots in local part, and local suffix from first +. Preserve domain dots. Return unique address count.

Read the original specification. Independently implement the function in solution.py and tests in test_manual.py. Do not run input() or file operations at module import. Run from course root: `python run_lab.py P18`. For judge submissions, adapt input/output separately under a main guard.
