number=[1,3,4,6,8,9]
newlist=[i*2 for i in number]
print(newlist)

string=[str(i) for i in number]
print(string)

greaterlist=[i for i in number if i>3]
print(greaterlist)

fruits=["Apple","Banana","Watermelon","Mango"]
letterlist=[i[0] for i in fruits]
print(letterlist)

odd=[i for i in range(1,21) if i%2!=0]
print(odd)