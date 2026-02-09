a=int(input())
b={}
c={}
i=0
while i<a:
    n,d,g=input().split()
    g=float(g)
    b[d]=b.get(d,0)+g
    c[d]=c.get(d,0)+1
    i=i+1
for i in b:
    print(i,b[i]/c[i])
