a=int(input())
b={}
i=0
while i<a:
    s=input()
    m=list(map(int,input().split()))
    b[s]=sum(m)/len(m)
    i=i+1

avg=sum(b.values())/len(b)
for i in b:
    print(i,b[i])
for i in b:
    if b[i]>avg:
        print(i)
