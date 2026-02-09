a=int(input())
b={}
i=0
while i<a:
    e=input()
    s=set(input().split())
    b[e]=s
    i=i+1

c=b[list(b.keys())[0]]
for i in b:
    c=c&b[i]
print(c)

all_cert=[]
for i in b:
    for j in b[i]:
        all_cert.append(j)

for i in b:
    for j in b[i]:
        if all_cert.count(j)==1:
            print(i,j)
