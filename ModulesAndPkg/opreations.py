#how to call functions in different python file

#Approach 1
import calculator
calculator.add(100,200)     #need to specify the moduel name in front of functions everytime
calculator.mul(100,200)

#appraoch 2
from calculator import add,mul
add(1,2)        #no need to speicify module name everytime
mul(10,20)

# approach 3
from calculator import *
add(10,20)
mul(1,2)



