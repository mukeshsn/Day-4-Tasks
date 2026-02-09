a=int(input())
b=[]
i=0
while i<a:
    b.append(list(map(int,input().split())))
    i=i+1

mx=0
junc=0
for i in range(len(b)):
    s=sum(b[i])
    if s>mx:
        mx=s
        junc=i
print(junc)

cols=len(b[0])
hmax=0
h=0
for j in range(cols):
    s=0
    for i in range(len(b)):
        s=s+b[i][j]
    if s>hmax:
        hmax=s
        h=j
print(h)
