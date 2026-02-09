a=list(input().split())
b={}
for i in a:
    b[i]=b.get(i,0)+1
m=max(b.values())
for i in b:
    if b[i]==m:
        print(i)
for i in b:
    if b[i]==1:
        print(i)
