a=int(input())
b=[]
c=[]
i=0
while i<a:
    x,y=input().split()
    if x in b or y in c:
        print("INVALID",x,y)
    else:
        b.append(x)
        c.append(y)
    i=i+1
