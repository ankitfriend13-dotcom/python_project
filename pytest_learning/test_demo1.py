#any pytest file name should start or end with test_/_test, in case we want to run the test cases with command
# any code should be mentioned in the method

# dont put the test method same name otherwise it will overrider

def test_firstprogram():        #testmethod - should always start with "test" keyword
    print("Hello")

def test_secondprogram():
    msg="Hello"
    assert msg=="Hi", "test case failed as string dont match"
