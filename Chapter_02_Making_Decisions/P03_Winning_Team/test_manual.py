"""P03 — independent manual tests, before automated feedback.
Fill in your own inputs AND expected outputs. No answers are supplied.
"""
import pytest
from solution import winning_team


# Each row: (a3, a2, a1, b3, b2, b1, expected),
@pytest.mark.parametrize("a3, a2, a1, b3, b2, b1, expected", [
    # 1. Normal Cases / 正常测试

    # 2. Boundary Cases / 边界测试

    # 3. Extreme Cases / 极端测试（仍符合题目约束）

    # 4. Invalid Cases / 无效测试（仅题目明确规定时）
    # If an exception is specified, use a separate pytest.raises test.

])
def test_winning_team(a3, a2, a1, b3, b2, b1, expected):
    assert winning_team(a3, a2, a1, b3, b2, b1) == expected
