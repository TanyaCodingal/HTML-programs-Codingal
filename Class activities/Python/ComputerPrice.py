class Computer :
    def __init__(self) :
        self.__maxPrice = 800

    def Sell(self) :
        print("Selling price :", self.__maxPrice)

    def SetMaxPrice(self, price) :
        self.__maxPrice = price

c = Computer()
c.Sell()

c.SetMaxPrice(1200)
c.Sell()