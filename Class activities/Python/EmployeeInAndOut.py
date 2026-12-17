class Employee() :
    def __init__(self) :
        print("Employee Appointed")

    def __del__(self) :
        print("Employee Fired")

def CreateEmp1() :
    print("Initialising...")
    emp1 = Employee()
    print("Initialised!!")
    return emp1

emp1 = CreateEmp1()