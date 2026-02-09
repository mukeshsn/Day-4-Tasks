a=int(input())
b={}
m=0
p=""
i=0
while i<a:
    pa,do,v=input().split()
    v=int(v)
    b[do]=b.get(do,0)+v
    if v>m:
        m=v
        p=pa
    i=i+1
print(b)
print(p)
