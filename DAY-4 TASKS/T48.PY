a=int(input())
b={}
m=0
res=""
i=0
while i<a:
    u,v=input().split()
    v=int(v)
    if u not in b or v>b[u]:
        b[u]=v
    if v>m:
        m=v
        res=u
    i=i+1
print(b)
print(res)
