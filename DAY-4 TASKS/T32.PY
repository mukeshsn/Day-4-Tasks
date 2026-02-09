a=int(input())
b={}
i=0
while i<a:
    c=input()
    y=list(map(int,input().split()))
    b[c]=sum(y)
    i=i+1

avg=sum(b.values())/len(b)
for i in b:
    print(i,b[i])
    if b[i]>avg:
        print(i)
