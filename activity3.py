l1=[1,2,3,4,5,6]
def double(x):
    return x*2
result=list(map(double,l1))
print(result)

names=["alice","kurt","dave"]
def upper(x):
    return x.upper()
l2=list(map(upper,names))
print(l2)