# Any Pytest file should start with test_
# pytest method names should start with test
# any code should be wrapped in method
# method name should have sense
# -k stands for method name execution, -s logs in output, -v stand for more info metadata
# you can run specific file with py.test <filename>
# you can mark (tag) tests @pytest.mark.smoke and then run with -m
# you can mark tests @pytest.mark.skip for skipping any test
# fixtures are used as setup and tear down methods for test cases- conftest file to generalize fixture
# fixture make it available to all test cases
import pytest


@pytest.mark.smoke
@pytest.mark.skip
def test_firstprogram():
    msg ="Hello"
    assert msg == "Hi", "Test failed"


def test_secondAddCreditCard():
    a = 4
    b = 6
    assert a+2 == b, "Addition failed"


