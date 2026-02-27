class Student:
    def __init__(self,sno,sname,smarks):
        self.sno = sno
        self.sname = sname
        self.smarks = smarks

    def __str__(self):
        return (self.sname)

    def dispstu(self):
        print("Roll number {} named {} got {} marks.".format(self.sno,self.sname,self.smarks))

#stu = Student(1,"Prashant",100)
#print(stu.sname)
#stu.dispstu()
