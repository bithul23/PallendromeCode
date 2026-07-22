list1=[10,"rossum",23.45]
print(list1,type(list1),id(list1))
list1.append(True)
print(list1,id(list1))
list1.append("python")
print(list1,type(list1),id(list1))
list1.append(2+3j)
print(list1,type(list1),id(list1))
