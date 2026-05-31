import pytest
#markers are used to group and run the test cases of a single group together
#using the custom marker

@pytest.mark.smoke
def test_firstProgram():
    print("running first program")

def test_secondProgram():
    print("running second program")

@pytest.mark.smoke
def test_thirdProgram():
    print("running third program")

#using skip marker(pre defiened), if there's any test cases which is failing and we need to skip it
@pytest.mark.smoke
@pytest.mark.skip
def test_fourthProgram():
    print("running fourth program")


#using xfail to skip reporting the failed test case in the report but will still execute that particular test case

@pytest.mark.smoke
@pytest.mark.xfail
def test_fifthProgram():
    print("running fith program, it will run but will not publish in the report")
    num=5
    assert num==6,"Test case failed but skipped"