a=int(input())
b={}
i=0
while i<a:
    c=input()
    s=set(input().split())
    b[c]=s
    i=i+1

st={}
for i in b:
    for j in b[i]:
        st[j]=st.get(j,0)+1

for i in st:
    if st[i]>1:
        print(i)

m=0
for i in b:
    if len(b[i])>m:
        m=len(b[i])
print(m)
