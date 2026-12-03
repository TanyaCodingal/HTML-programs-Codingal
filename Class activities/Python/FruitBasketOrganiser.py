b1={"apple","banana","mango","apple","grape"}
b2={"mango","kiwi","banana","kiwi"}

print("Basket 1 Fruits :",b1)
print("Basket 2 Fruits :",b2)

b1.add("orange")
print("Basket 1 after adding fruit :",b1)

common=b1.intersection(b2)
print("Common fruits in both baskets :",common)

import array as arr
count=arr.array('i',[3,5,2,4])
print("Fruit count array :",count)

count.insert(0,1)
count.append(6)
print("Fruit count array after update :",count)

c4=count.count(4)
print("Number of times 4 appeared :",c4)

count.reverse()
print("Data in reversed order :",count)

print("\n===== CLASS FRUIT BASKET ORGANISER =====")
print("Basket 1 :",b1)
print("Basket 2 :",b2)
print("Shared fruits :",common)
print("Fruit count array :",count)
print("==============================================")