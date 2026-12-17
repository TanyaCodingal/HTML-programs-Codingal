class Student :
    def __init__(self, name, grade, age) :
        self.name = name
        self.grade = grade
        self.age = age

    def displayValues(self):
        print("\nName :", self.name)
        print("Grade :", self.grade)
        print("Age :",self.age)

s1 = Student("Tanya", 7, 12)
s1.displayValues()

s2 = Student("Myra", 6, 11)
s2.displayValues()