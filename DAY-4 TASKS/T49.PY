a=int(input())
b={}
i=0
while i<a:
    o,r=input().split()
    it=input().split()
    if len(it)==0:
        print(o)
    if len(it)!=len(set(it)):
        print(r)
    i=i+1
