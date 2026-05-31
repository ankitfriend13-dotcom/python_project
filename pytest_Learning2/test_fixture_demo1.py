
# fixture-is similar to setup and teardown methods before and after executing the test cases

#declaring fixture before each test case

import pytest

@pytest.fixture()
def setup():
    print("I will execute before the test case")
    yield                       #this is a teardown keyword, used to run the code after the testcases have been executed
    print("I will execute after the test case")

def test_demo1(setup):                  #passing setup as an argument in the method to call the fixture before and after
    print("Running the test casedemo 1")


