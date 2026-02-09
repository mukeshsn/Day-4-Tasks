a=int(input())
b={}
i=0
while i<a:
    d=input()
    s=input().split()
    b[d]=s
    i=i+1

for i in b:
    if "OFF" in b[i]:
        print(i)

for i in b:
    if "OFF" not in b[i]:
        print(i)
