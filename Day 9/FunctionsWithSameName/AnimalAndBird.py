# using two approach to import similar function name from different modules

# Approach 1:       ---- Calling the functions with module name------

import animal
import Bird

print("---- Calling the functions with module name------")
animal.fly()
animal.color()

                        # Both modules have similar name so we can use module_name.function_name to call same function names
Bird.fly()
Bird.color()


# Approach 2:
"""
from animal import *        
from Bird import *      

# in this scenario we can directly call the functions from both module but distinguishing between same name functions is not possible

# example
        #   fly()
        #   color()
        # its not possible to distinguish between which function belongs to which module

# so we can do this

"""

from animal import *

print("\n---- Calling the functions without module name------")
fly()
color()

from Bird import *
fly()
color()




