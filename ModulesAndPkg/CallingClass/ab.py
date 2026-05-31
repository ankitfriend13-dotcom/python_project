# Approach 1
import a
import b

# to import module of a class, we need to create one object

obj=a.Animal()
obj.display()

obj2=b.Bird()
obj2.display()


# Apporach 2

from a import Animal
from b import Bird

obj1=Animal()
obj1.display()

obj2=Bird()
obj2.display()
