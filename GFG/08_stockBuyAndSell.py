arr=[61 ,44 ,70 ,78 ,73 ,95 ,27 ,1]
minSoFar = arr[0]
res = 0
for i in range (1,len(arr)):
    minSoFar=min(minSoFar,arr[i])
    res=max(res,arr[i]-minSoFar)
print(minSoFar)
print(res)