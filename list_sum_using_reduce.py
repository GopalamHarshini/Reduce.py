from functools import reduce
l=[1,2,3,4]
res=reduce(lambda x,y:x+y,l,10)
print(res)