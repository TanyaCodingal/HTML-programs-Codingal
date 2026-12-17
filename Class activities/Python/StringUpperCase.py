class IOString() :
    def __init__(self) :
        self.str1 = ""

    def getString(self) :
        self.str1 = input("Enter the string :")

    def printString(self) :
        print("String in upper case :",self.str1.upper())

io = IOString()

io.getString()
io.printString()