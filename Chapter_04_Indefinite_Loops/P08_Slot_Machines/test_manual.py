"""P08 — independent manual tests, before automated feedback.
Fill in your own inputs AND expected outputs. No answers are supplied.
"""
import pytest
from solution import slot_machines


# Each row: (quarters, first, second, third, expected),
@pytest.mark.parametrize("quarters, first, second, third, expected", [
    # 1. Normal Cases / 正常测试

    # 2. Boundary Cases / 边界测试

    # 3. Extreme Cases / 极端测试（仍符合题目约束）

    # 4. Invalid Cases / 无效测试（仅题目明确规定时）
    # If an exception is specified, use a separate pytest.raises test.

])
def test_slot_machines(quarters, first, second, third, expected):
    assert slot_machines(quarters, first, second, third) == expected
