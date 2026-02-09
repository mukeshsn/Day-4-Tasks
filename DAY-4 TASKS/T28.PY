a=int(input())
b={}
i=0
while i<a:
    v,d,s=input().split()
    if s=="HIGH":
        print(v,d,s)
    b[v]=b.get(v,0)+1
    i=i+1
print(b)
