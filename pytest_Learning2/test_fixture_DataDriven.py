import pytest


#------------taking the data from fixture through return----

@pytest.mark.usefixtures("setup4")
class TestDemo:
    def test_Demo1(self,setup4):
        print("Running the demo1")
        print(setup4)
        print(setup4[0])                #accessing data from fixture
        print(setup4[1])
        print(setup4[2])


#----------taking the data from fixture using "param"---------


class TestDemo2:
    def test_Demo2(self,crossBrowser):
        print("Running the demo2")
        print(crossBrowser)



#------------------accessing multiple values using param

class TestDemo3:
    def test_demo3(self,crossBrowser2):
        print("Running the demo3")
        print(crossBrowser2)        #all the data present will be printed

        # if we want to print "john" from the data only
        print(crossBrowser2[1])



