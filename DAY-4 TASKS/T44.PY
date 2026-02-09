a=int(input())
b={}
i=0
while i<a:
    u=input()
    d=list(map(int,input().split()))
    b[u]=d
    i=i+1

limit=int(input())
for i in b:
    if sum(b[i])>limit:
        print(i)

m=0
res=""
for i in b:
    avg=sum(b[i])/len(b[i])
    if avg>m:
        m=avg
        res=i
print(res)
