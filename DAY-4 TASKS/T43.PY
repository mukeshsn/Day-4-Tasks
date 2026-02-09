a=int(input())
b={}
c={}
i=0
while i<a:
    s,u=input().split()
    b[s]=b.get(s,0)+1
    c[u]=c.get(u,0)+1
    i=i+1
print(b)
for i in c:
    if c[i]>1:
        print(i)
