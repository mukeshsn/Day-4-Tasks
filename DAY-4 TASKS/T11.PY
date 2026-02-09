a=set(input().split())
b=int(input())
i=0
while i<b:
    r=set(input().split())
    if len(a&r)/len(a)>=0.7:
        print("MATCH")
    print(a-r)
    i=i+1
