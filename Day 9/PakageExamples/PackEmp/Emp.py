class Employee:
    def __init__(self,ename,eid,sal):
        self.ename=ename
        self.eid=eid
        self.sal=sal

    def dispemp(self):
        print(self.ename,self.eid,self.sal)