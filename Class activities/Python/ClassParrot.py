class Parrot :
    scientific_name = "Psittaciformes"
    def __init__(self, name, age, species) :
        self.name = name
        self.age = age
        self.species = species

def input1() :
    name1 = input("Enter the name of parrot 1 :")
    age1 = int(input("Enter the age of parrot 1 :"))
    species1 = input("Enter the species of parrot 1 :")
    return name1, age1, species1

name1, age1, species1 = input1()
obj1 = Parrot(name1, age1, species1)

name1, age1, species1 = input1()
obj2 = Parrot(name1, age1, species1)

print("\n----------------------------")
print(" Name of parrot :", obj1.name)
print(" Age of parrot :", obj1.age)
print(" Species of parrot :", obj1.species)
print("----------------------------")

print("\n----------------------------")
print(" Name of parrot 2 :", obj2.name)
print(" Age of parrot 2 :", obj2.age)
print(" Species of parrot 2 :", obj2.species)
print("----------------------------")