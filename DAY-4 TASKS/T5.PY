a=int(input())
b={}
c={}
i=0
while i<a:
    s,bo,d=input().split()
    d=int(d)
    if d>7:
        print(s)
    c[bo]=c.get(bo,0)+1
    i=i+1
print(c)
