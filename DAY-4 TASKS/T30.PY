a=int(input())
b={}
u=set()
i=0
while i<a:
    s=input()
    q=set(input().split())
    b[s]=q
    u=u|q
    i=i+1

for i in b:
    if b[i]==u:
        print(i)

for i in u:
    f=False
    for j in b:
        if i in b[j]:
            f=True
    if not f:
        print(i)
