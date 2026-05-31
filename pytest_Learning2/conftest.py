import pytest

#------ using the fixture from conftest file-----
@pytest.fixture()
def setup2():
    print("I will execute first")
    yield
    print("I will execute in the end")

# -------scope of fixtures---------
# class
# module
# session
# package

#defining the scope

@pytest.fixture(scope="class")
def setup3():
    print("I will execute first")
    yield
    print("I will execute in the end")


#-----------------data driven fixture------------------------
#two types-
#   Returning the data from fixture
#   Defining the data into fixture

#---------------------returing the data from fixtures-------------

@pytest.fixture()
def setup4():
    print("i will execute first")
    return ["john","Cena","cantsee@gmail.com"]



#------------------passing the data from fixtures using param-----

@pytest.fixture(params=["Chrome","Firefox","IE"])
def crossBrowser(request):
    print("I will execute first")
    return request.param


#------------passing mutliple data in group using param-----

@pytest.fixture(params=[("Chrome","John"),("Firefox","Cena"),"IE"])
def crossBrowser2(request):
    print("I will execute first")
    return request.param
