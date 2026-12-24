class clasPriv :
    __privateVar = 10

    def __privMeth(self) :
        print("Private method unlocked")

    def Hello(self) :
        print("Value of private variable :",clasPriv.__privateVar)

obj = clasPriv()
obj.Hello()
obj.__privMeth()