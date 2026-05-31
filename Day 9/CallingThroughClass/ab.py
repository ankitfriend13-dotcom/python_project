import a
import b

obj1=a.Animal()
obj2=b.Bird()

obj1.display()
obj2.display()

# we can either import module or can import class from a module--
from a import Animal
from b import Bird

 # But in both cases we call the display() through objects only

