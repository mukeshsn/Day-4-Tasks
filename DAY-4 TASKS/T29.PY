a=int(input())
b={}
c={}
i=0
while i<a:
    p,e=input().split()
    e=int(e)
    b[p]=b.get(p,0)+e
    c[p]=c.get(p,0)+1
    i=i+1

for i in b:
    print(i,b[i])

m=0
res=""
for i in b:
    avg=b[i]/c[i]
    if avg>m:
        m=avg
        res=i
print(res)
