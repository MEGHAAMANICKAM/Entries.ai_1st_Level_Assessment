arr=list(map(int,input().split()))
target=int(input())
list1=[]

for i in range(len(arr)):
    for j in range(i,len(arr)):
        if arr[i]+arr[j] == target:
            if [arr[i],arr[j]] not in list1 and arr[i]!=arr[j]: 
                if list1==[]:
                    if arr[i]==arr[j]:
                        list1.append([arr[i],arr[j]])
                list1.append([arr[i],arr[j]])



print(list1)
            
        