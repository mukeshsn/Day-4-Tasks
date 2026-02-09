a=list(map(int,input().split()))
b=sum(a)/len(a)
m=max(a)
print(a.index(m))
for i in range(len(a)):
    if a[i]<b:
        print(i)
