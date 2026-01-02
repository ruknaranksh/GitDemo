# Any Pytest file should start with test_
# pytest method names should start with test
# any code should be wrapped in method
import pytest


@pytest.mark.smoke
def test_firstProgram():
    print("hello")


@pytest.mark.xfail
def test_secondCreditCard():
    print("Good Morning")


def test_crossBrowser(crossBrowser):
    print(crossBrowser)