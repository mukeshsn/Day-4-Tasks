a=int(input())
b=[]
i=0
while i<a:
    b.append(set(input().split()))
    i=i+1

u=set()
for i in b:
    u=u|i
print(u)

c=b[0]
for i in b:
    c=c&i
print(c)
