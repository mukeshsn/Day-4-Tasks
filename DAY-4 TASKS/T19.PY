a=int(input())
b=[]
i=0
while i<a:
    b.append(set(input().split()))
    i=i+1
for i in b:
    if i!=b[0]:
        print("FAULTY")
