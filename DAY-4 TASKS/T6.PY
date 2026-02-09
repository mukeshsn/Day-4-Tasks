a=int(input())
b={}
i=0
while i<a:
    e=input()
    s=set(input().split())
    b[e]=s
    i=i+1

for i in b:
    if "Python" in b[i] and "SQL" in b[i]:
        print(i)

u=set()
for i in b:
    u=u|b[i]
print(u)

v=None
for i in b:
    if v is None:
        v=b[i]
    else:
        v=v&b[i]
print(v)
