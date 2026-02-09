a=int(input())
b={}
i=0
while i<a:
    c,d=input().split()
    d=int(d)
    if d>10000:
        b[c]=d*0.8
    elif d>5000:
        b[c]=d*0.9
    else:
        b[c]=d
    i=i+1
print(b)
