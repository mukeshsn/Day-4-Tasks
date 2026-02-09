a=int(input())
b={}
i=0
while i<a:
    c=input()
    v=list(map(int,input().split()))
    b[c]=sum(v)/len(v)
    i=i+1
print(b)
print(max(b,key=b.get))
