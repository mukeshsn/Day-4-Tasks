a=input().split()
b={}
for i in a:
    e=i.split('.')[-1]
    b.setdefault(e,[]).append(i)
print(b)
