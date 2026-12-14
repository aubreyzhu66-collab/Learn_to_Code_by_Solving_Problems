"""P02 — independent manual tests, before automated feedback.
Fill in your own inputs AND expected outputs. No answers are supplied.
"""
import pytest
from solution import cone_volume


# Floating-point results are compared with a numerical tolerance.
# Each row: (radius, height, expected),
@pytest.mark.parametrize("radius, height, expected", [
    # 1. Normal Cases / 正常测试

    # 2. Boundary Cases / 边界测试

    # 3. Extreme Cases / 极端测试（仍符合题目约束）

    # 4. Invalid Cases / 无效测试（仅题目明确规定时）
    # If an exception is specified, use a separate pytest.raises test.

])
def test_cone_volume(radius, height, expected):
    assert cone_volume(radius, height) == pytest.approx(expected, rel=1e-6, abs=1e-8)
