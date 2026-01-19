names=["Siddhant","Aarav","Neha","Rajesh"]
marks=[98,95,100,94]
l1=list(zip(names,marks))
print(l1)
for x,y in l1:
    print(f"{x}:{y}")