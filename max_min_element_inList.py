from functools import reduce
l=[90,98,76,56,45]
res=reduce(lambda x,y:max(x,y),l)
print(res)

result=reduce(lambda x,y:min(x,y),l)
print(result)