a={"a","b","c"}
b={"d","e","f","a"}

result=a.union(b)
#intersection: 
# inter=a.intersection(b)
# a.intersection_update(b)

diff=a.difference(b)
a.difference_update(b)

print(result)
# print(inter)
print(diff)
print(a)