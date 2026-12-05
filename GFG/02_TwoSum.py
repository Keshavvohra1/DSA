arr=[2,7,11,15]
target=18
dic={}
''' 
# Brute Force
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if (arr[i]+arr[j]==target):
            print(arr[i],arr[j])
'''
            
for i in range(len(arr)):
    dic[arr[i]]=dic.get(arr[i],0)+1

for i in range(len(arr)):
    if (target - arr[i] in dic) and (target - arr[i] != arr[i] or dic[arr[i]] > 1):
        print(f"{arr[i]} + {target - arr[i]} = {target}")
        break