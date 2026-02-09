a=int(input())
b={}
i=0
while i<a:
    x,y=input().split()
    b[x]=int(y)
    i=i+1

c=int(input())
d={}
i=0
while i<c:
    x,y=input().split()
    d[x]=int(y)
    i=i+1

for i in d:
    if i in b:
        b[i]+=d[i]
    else:
        b[i]=d[i]
print(b)
