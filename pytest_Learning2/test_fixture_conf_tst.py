#---------------conftest---------------------

#if we want to run the fixture before every test case present inside the directory then we can declare the fixture in conftest file
# When we try to execute any test case which has fixture then first it will look for the fixture inside the conftest file


#in the below program, fixture will execute for each test case present inside the class
import pytest

@pytest.mark.usefixtures("setup2")
class Testdemo:                 # Note----- when we define the class we need to put name as "Test_class name" OR "TestDemo"
    def test_Demo1(self):
        print("Running the first demo test case")

    def test_Demo2(self):
        print("Running the second demo test case")




#---- Scope of fixtures---------------------------------
#suppose we want to initialze the browser and close the browser once all the test case are executed,
# we dont want to run fixtures for each test case

#scope is defined when we create fixture in the conftest file

@pytest.mark.usefixtures("setup3")
class Test_demo2:
    def test_demo1(self):
        print("Running the first test case")

    def test_demo2(self):
        print("running the second test case")


