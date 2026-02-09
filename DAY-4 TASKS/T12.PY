a=int(input())
b=set()
c={}
i=0
while i<a:
    v,ca=input().split()
    if v in b:
        print("INVALID",v)
    else:
        b.add(v)
        c[ca]=c.get(ca,0)+1
    i=i+1
print(c)
