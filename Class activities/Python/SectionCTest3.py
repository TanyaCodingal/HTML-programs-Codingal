names={"Emma":98,"Sam":99,"Daniel":87,"Anne":85,"Isabelle":91}

sum=0
for i in names.values():
    sum=sum+i

num=len(names)

avg=sum/num
print(avg)

high=max(names)
highScore=names.get(high)
print("Highest marks in the class :",high,"\n Marks :",highScore)

low=min(names)
lowScore=names.get(low)
print("Lowest marks in the class :",low,"\n Marks :",lowScore)

name=input("Enter the name of the student you want to find :")
if name in names:
    print(name,"got",names.get(name),"marks")
    nameStat=True
else:
    print("Oops! Student not found...")
    nameStat=False

print("\n====================================================")
print("-Grade list :",names)
print("-Average marks :",avg)
print("-Highest marks in the class :",high,"-",highScore,"marks")
print("-Lowest marks in the class :",low,"-",lowScore,"marks")
print("-Name of searched-up student :",name)
print("-Searched-up student in grade list :",nameStat)
print("====================================================")