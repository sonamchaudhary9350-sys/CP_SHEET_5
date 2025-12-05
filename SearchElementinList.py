a=list(map(int,input().split()))
b=int(input("enter the no to search : "))
c=0
for i in a:
    if i==b:
        c=c+1
if c>0:
    print(c)
else:
    print(0)