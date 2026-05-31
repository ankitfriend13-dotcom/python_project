# Pack1--> Mod1--->Display()
# Pack1--->Pack2---->Mod2--->Show()

# Cal2_Mod1andMod2 is outside pack and will call both the functions display() and show()


import sys

sys.path.append("C:/Users/Ankit/PycharmProjects/pythonProject/Day 9/PakageExamples/Pack1")

import Mod1

sys.path.append("C:/Users/Ankit/PycharmProjects/pythonProject/Day 9/PakageExamples/Pack1/Pack2")

import Mod2

obj1=Mod1.A()
obj2=Mod2.B()

obj1.display()
obj2.show()