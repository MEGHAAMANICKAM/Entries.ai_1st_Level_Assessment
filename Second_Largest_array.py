arr=list(map(int,input().split()))
max1=max(arr)
arr.remove(max1)
max2=max(arr)

if arr.count(max2)>=2:
    print(-1)
else:
    print(max2)