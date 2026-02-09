a=int(input())
b={}
i=0
while i<a:
    c=input()
    s=list(map(int,input().split()))
    b[c]=sum(s)
    i=i+1
print(b)
print(max(b,key=b.get))
