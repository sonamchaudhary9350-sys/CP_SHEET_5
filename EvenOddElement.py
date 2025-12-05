a=list(map(int,input().split()))
countOdd=0
countEven=0
for i in a:
    if i%2!=0:
        countOdd+=1
    else:
        countEven+=1
print(countOdd-countEven)
