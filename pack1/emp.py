class Employee:
    def __init__(self,eid,ename,esal):
        self.eid = eid
        self.ename = ename
        self.esal = esal

    def __string__(self):
        return(self.ename)

    def display(self):
        print("This is display method of Employee class.")

#emp = Employee(101,"Prashant",240877)
#print(emp.ename)
#emp.display()