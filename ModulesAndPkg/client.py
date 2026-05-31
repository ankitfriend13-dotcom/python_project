# we need to import module1 and module2 from pack1 package

# to do that we need to import sys module(in-built)
#sys.path.append(path)
import sys
sys.path.append("/ModulesAndPkg/pack1")
#to get path, right click on package>copy path
# change the backward slashes to forward slashes

# Approach 1
import module1
import module2

module1.display()
module2.show()

# Approach 2

from module1 import *
from module2 import *
display()
show()


