items=["pencil","eraser","scale","notebook","glue","sharpner"]
count=[10,20,12,5,0,50]

inventory={k:v for k,v in zip(items,count)}
print("Inventory :",inventory)

inStock=[i for i in items if inventory[i]>0]
print("Items in stock :",inStock)

choice=input("Enter the item you wish to purchase :")
if choice not in inventory or inventory[choice]==0:
    print(choice,"is out of stock")
    exit()

prices=[10,2,6,50,20,4]
p={k:v for k,v in zip(items,prices)}
print("Prices of each item :",p)

markup=int(input("Enter the markup amount to every price :"))

markupPrice=list(map(lambda p : p + markup,prices))
print("Marked up prices :",markupPrice)

itemIndex=items.index(choice)
choicePrice=markupPrice[itemIndex]
print("Price of",choice,"after markup:",choicePrice)

inventory[choice]=inventory[choice]-1
print(choice,"purchased. Remaining stock :",inventory[choice])

print("\n====SCHOOL STORE INVENTORY CHECKER====")
print(" ITEM BOUGHT       :",choice)
print(" PRICE PAID        :",choicePrice)
print(" UPDATED INVENTORY :",inventory)
print("======================================")