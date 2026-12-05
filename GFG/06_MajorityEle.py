# arr=[1, 1, 2, 1, 3, 5, 1]
# dic={}
# for items in arr:
#     dic[items]=dic.get(items,0)+1
    
# for k,v in dic.items():
#     if len(arr)%2<v:
#         print(k,v)
#     else:
#         print(False)

arr = [1, 1, 2, 1, 3, 5, 1]

candidate = None
count = 0

# Find candidate
for num in arr:
    if count == 0:
        candidate = num
    count += 1 if num == candidate else -1

# Verify candidate
if arr.count(candidate) > len(arr) // 2:
    print(candidate)
else:
    print(-1)