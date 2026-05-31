# approach 1
import animal
import Bird

animal.fly()
animal.color()

Bird.fly()
Bird.color()

# APPROACH 2

from animal import *
from Bird import *
fly()              # it will take the lastest import so it will take Bird module
color()

#so we should import the module everytime we need to call speicifc functions
# thats the limitation of Approach 2


