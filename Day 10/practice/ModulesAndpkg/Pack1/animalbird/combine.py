import sys

sys.path.append("/Day 10/practice/ModulesAndpkg/Pack1")
import Animals
import Birds

obj1=Animals.A()
obj2=Birds.B()

obj1.display()
obj2.display()

from Animals import A
from Birds import B

obj1=A()
obj2=B()
obj1.display()
obj2.display()
i=obj1.a
j=obj1.b

obj2.sum(i,j)

