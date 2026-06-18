from functools import reduce
l=[6,8,7,9,5]
res=list(map(lambda x:(x**2),l))
print(res)
result=reduce(lambda x,y:x*y,l)
print(result)
