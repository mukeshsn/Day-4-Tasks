a=int(input())
b={}
i=0
while i<a:
    s=input()
    p=set(input().split())
    b[s]=p
    i=i+1

for i in b:
    for j in b[i]:
        if j in b and i in b[j]:
            print(i,j)

all_students=set(b.keys())
chosen=set()
for i in b:
    chosen=chosen|b[i]

for i in all_students:
    if i not in chosen:
        print(i)
