a=list(map(int,input().split()))
b=list(map(int,input().split()))
c=[]
if len(a)==len(b):
    for i in range(len(a)):
        c.append(a[i]+b[i])
    print(c)
else:
    print("they are not in a fixed length")