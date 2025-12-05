a=list(map(int,input().split()))
b=a[0]
c=a[0]
for i in a:
    if i>b:
        b=i
    if i<c:
        c=i
print(b,c)