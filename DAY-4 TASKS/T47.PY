a=int(input())
b={}
i=0
while i<a:
    d=input()
    h=list(map(int,input().split()))
    b[d]=sum(h)
    i=i+1

avg=sum(b.values())/len(b)
for i in b:
    print(i,b[i])
    if b[i]>avg:
        print(i)
