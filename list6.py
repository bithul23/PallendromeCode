nov=int(input("ENter How Many Values U WAnt :"))
if(nov<=0):
    print("{} is Invalid Input".format(nov))
else:
    even=[]
    for i in range(1,nov+1):
        values=int(input("Enter {}st Value".format(i)))
        if(values%2==0):
            even.append(values)
print("list of Values",even)
    