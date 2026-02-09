a=int(input())
b=[]
i=0
while i<a:
    c=input()
    if c!="" and c not in b:
        b.append(c)
    i=i+1
print(b)
