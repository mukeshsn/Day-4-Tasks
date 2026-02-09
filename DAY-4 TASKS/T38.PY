a=int(input())
b={}
i=0
while i<a:
    f=input()
    d=list(map(int,input().split()))
    b[f]=sum(d)/len(d)
    i=i+1
print(b)
print(max(b,key=b.get))
