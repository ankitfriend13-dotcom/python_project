#package1-> module1->display()
#package1->package3->module2->show()

#importing package 1
import sys
sys.path.append("/ModulesAndPkg/package1")
import module1


#importing package 2
sys.path.append("/ModulesAndPkg/package1/package2")
import module2

module1.display()
module2.show()


# Approach 2
from module1 import *
from module2 import *

display()
show()



