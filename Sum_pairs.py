arr = list(map(int, input().split()))
target = int(input())
list1 = []
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == target:
            pair = sorted([arr[i], arr[j]])
            if pair not in list1:
                list1.append(pair)

print(list1)