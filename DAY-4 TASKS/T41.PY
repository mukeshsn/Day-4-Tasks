a=int(input())
b={}
u=set()
i=0
while i<a:
    s=input()
    l=set(input().split())
    b[s]=l
    u=u|l
    i=i+1

for i in b:
    if b[i]==u:
        print(i)
    if len(b[i])<len(u)/2:
        print(i)
