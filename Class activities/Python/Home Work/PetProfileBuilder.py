class pet :
    print("Program status : RUNNING")

petObj = pet()

class petProfile :

    category = "Pet"

    def __init__(self, name, animal_type, age, favourite_food) :

        self.name = name
        self.animal_type = animal_type
        self.age = age
        self.favourite_food = favourite_food

pet1 = petProfile("Bruno", "Cat", 2, "Fish")
pet2 = petProfile("Ruby", "Dog", 1, "Biscuits")

print("---------------------------------------")
print("Pet 1 category :",pet1.category)
print("Name of pet 1 :", pet1.name)
print("Type of pet 1 :",pet1.animal_type)
print("Age of pet 1 :",pet1.age)
print("Favourite food of pet 1 :",pet1.favourite_food)
print("---------------------------------------")
print("\n---------------------------------------")
print("Pet 2 category :",pet2.category)
print("Name of pet 2 :", pet2.name)
print("Type of pet 2 :",pet2.animal_type)
print("Age of pet 2 :",pet2.age)
print("Favourite food of pet 2 :",pet2.favourite_food)
print("---------------------------------------")