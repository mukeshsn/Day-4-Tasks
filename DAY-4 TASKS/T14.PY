a=int(input())
v=[]
iv=[]
i=0
while i<a:
    p=input()
    d=False
    s=False
    for j in p:
        if j.isdigit():
            d=True
        if not j.isalnum():
            s=True
    if d and s:
        v.append(p)
    else:
        iv.append(p)
    i=i+1
print(v,iv)
