a=int(input())
b={}
i=0
while i<a:
    s=input()
    d=set(input().split())
    b[s]=d
    i=i+1

all_days=None
for i in b:
    if all_days is None:
        all_days=b[i]
    else:
        all_days=all_days|b[i]

for i in b:
    print(i,len(b[i]))
    if b[i]==all_days:
        print(i)
