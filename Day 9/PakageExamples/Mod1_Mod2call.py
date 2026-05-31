# Pack1---> Mod1 and Mod2
# Mod1_Mod2 is outside Pack1

import sys

sys.path.append("C:/Users/Ankit/PycharmProjects/pythonProject/Day 9/PakageExamples/Pack1")

import Mod1
import Mod2
obj1=Mod1.A()
obj2=Mod2.B()

obj1.display()
obj2.show()