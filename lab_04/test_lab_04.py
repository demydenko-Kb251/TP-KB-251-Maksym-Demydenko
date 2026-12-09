import pytest
from lab_04 import to_rpn, evaluate_rpn


def test_example():
    rpn = to_rpn("3 + 4 * 2 / (1 - 5) ^ 2")
    assert " ".join(rpn) == "3 4 2 * 1 5 - 2 ^ / +"
    assert evaluate_rpn(rpn) == 3.5


@pytest.mark.parametrize("expression,result", [("2+3*4",14), ("(2+3)*4",20), ("2^3^2",512), ("-2^2",-4), ("2^-2",0.25), ("12.5+0.5",13)])
def test_evaluation(expression, result):
    assert evaluate_rpn(to_rpn(expression)) == result


def test_invalid():
    with pytest.raises(ValueError):
        to_rpn("(2+3")
    with pytest.raises(ZeroDivisionError):
        evaluate_rpn(to_rpn("10/0"))
