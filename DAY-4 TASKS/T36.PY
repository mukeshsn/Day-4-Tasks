a=int(input())
b={}
i=0
while i<a:
    acc,amt,t=input().split()
    amt=int(amt)
    if acc not in b:
        b[acc]=0
    if t=="CREDIT":
        b[acc]+=amt
    else:
        b[acc]-=amt
    i=i+1
print(b)
print(max(b,key=b.get))
