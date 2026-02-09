a=int(input())
b={}
i=0
while i<a:
    c=input()
    d=list(map(int,input().split()))
    b[c]=d
    i=i+1

for i in b:
    print(i,len(b[i]))

m=0
s=""
for i in b:
    if len(b[i])>m:
        m=len(b[i])
        s=i
print(s)
