a=int(input())
m=-1000
w=0
best=0
i=0
while i<a:
    b=list(map(int,input().split()))
    s=sum(b)/len(b)
    print(s)
    for j in b:
        if j>m:
            m=j
    if s>best:
        best=s
        w=i+1
    i=i+1
print(m,w)
