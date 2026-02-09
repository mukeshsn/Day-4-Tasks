a=int(input())
b=[]
i=0
while i<a:
    t=set(input().split())
    if len(t)==0:
        print("INVALID")
    b.append(t)
    i=i+1

c=b[0]
for i in b:
    c=c&i
print(c)
