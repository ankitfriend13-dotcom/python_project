class Student:
    def __init__(self,sname,sid,percent):
        self.sname=sname
        self.sid=sid
        self.percent=percent

    def dispstu(self):
        print(self.sname,self.sid,self.percent)
