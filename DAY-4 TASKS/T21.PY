a=int(input())
b={}
i=0
while i<a:
    s=input()
    q=set(input().split())
    b[s]=q
    i=i+1

u=set()
for i in b:
    u=u|b[i]
print(len(u))

for i in b:
    if b[i]==u:
        print(i)
