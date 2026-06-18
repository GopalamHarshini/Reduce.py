from functools import reduce
s=['p','y','t','h','o','n']
res=reduce(lambda x,y:x+y,s)
print(res)