class Parent :
    def __init__(self, eyeColor, height, quirk) :
        self.eyeColor = eyeColor
        self.height = height
        self.quirk = quirk

    def Display(self) :
        print("Eye color :", self.eyeColor)
        print("Height :", self.height, "cm")
        print("Quirk :", self.quirk)

class Child(Parent) :
    def __init__(self, name, age, eyeColor, height, quirk) :
        self.name = name
        self.age = age
        super().__init__(eyeColor, height, quirk)

    def Display(self):
        print("\nName :", self.name)
        print("Age :", self.age)
        return super().Display()

    def Hobby(self, hobby) :
        print("Hobby :",hobby)

ob = Child("Yash", "13", "Brown", "121.92", "Mole on left cheek")
ob.Display()
ob.Hobby("Playing football")

print("\n =Child is subclass of parent :", issubclass(Child,Parent))