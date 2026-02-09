a=int(input())
b={}
i=0
while i<a:
    p,s=input().split()
    s=int(s)
    if p in b:
        print("INVALID",p)
    else:
        b[p]=s
    i=i+1

for i in sorted(b,key=b.get,reverse=True):
    print(i,b[i])
