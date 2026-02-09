a=int(input())
b=set()
c={}
i=0
while i<a:
    x,y=input().split()
    if (x,y) in b:
        print("DUPLICATE",x,y)
    b.add((x,y))
    c[x]=c.get(x,0)+1
    i=i+1
print(c)
