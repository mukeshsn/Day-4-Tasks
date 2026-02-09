a=int(input())
b=set()
i=0
while i<a:
    x,y=input().split()
    if (x,y) in b:
        print("INVALID",x,y)
    else:
        b.add((x,y))
    i=i+1
