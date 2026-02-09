a=int(input())
b={}
i=0
while i<a:
    t=input()
    s=set(input().split())
    b[t]=s
    i=i+1

for i in b:
    if len(b[i])==0:
        print(i)

c=b[list(b.keys())[0]]
for i in b:
    c=c&b[i]
print(c)
