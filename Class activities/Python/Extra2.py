''' Parent class - Product
    Constructor parameters - name, price
    Child class(es) - Mobile(10% discount), Laptop(15% discount)
    === OriginalPrice-[OriginalPrice*{DiscountPercent/100}] ===
    Use a Display method'''

class Product :
    def __init__(self, name, price) :
        self.name = name
        self.price = price

    def Display(self) :
        print("Name :", self.name)
        print("Price :", self.price)

class Mobile(Product) :
    def __init__(self, discount, name, price) :
        self.discount = discount
        super().__init__(name, price)

    def Display(self) :
        print("\nName :", self.name)
        print("Price :", self.price)

        discountPrice = self.price * (self.discount / 100)
        finalValue = self.price - discountPrice

        print("Discounted percent :", self.discount)
        print("Discounted amount :", discountPrice)
        print("Final amount to pay :", finalValue)

class Laptop(Product) :
    def __init__(self, discount, name, price) :
        self.discount = discount
        super().__init__(name, price)

    def Display(self) :
        print("\nName :", self.name)
        print("Price :", self.price)

        discountPrice = self.price * (self.discount / 100)
        finalValue = self.price - discountPrice

        print("Discounted percent :", self.discount)
        print("Discounted amount :", discountPrice)
        print("Final amount to pay :", finalValue)

m = Mobile(10, "IPhone 17", 18000)
m.Display()

l = Laptop(15, "Windows 11", 16000)
l.Display()