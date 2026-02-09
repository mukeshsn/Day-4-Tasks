a=int(input())
b={}
u=set()
mx=0
res=""
i=0
while i<a:
    p=input()
    k=set(input().split())
    b[p]=k
    u=u|k
    if len(k)>mx:
        mx=len(k)
        res=p
    i=i+1

c=b[list(b.keys())[0]]
for i in b:
    c=c&b[i]

print(len(u))
print(c)
print(res)
