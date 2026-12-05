# arr = [1,2,3,4] #output [24,12,8,6]
# c=[]
# for i in range(len(arr)):
#     temp=1
#     for j in range(len(arr)):
#         if arr[i]!=arr[j]:
#             temp*=arr[j]
#     c.append(temp)
# print(c)

# ⭐ 2nd Approach  SC:->O(n) TC:->O(n)
'''
arr=[10, 3, 5, 6, 2]
prefix=[1]*len(arr)
suffix=[1]*len(arr)

for i in range(1,len(arr)):
        prefix[i]=prefix[i-1]*arr[i-1]

for i in range(len(arr)-2,-1,-1):
        suffix[i]=suffix[i+1]*arr[i+1]
ans=[1]*len(arr)

for i in range(len(arr)):
    ans[i]=(suffix[i]*prefix[i])
print(ans)
'''

# 🔥 Efficient Approach SC:O(1) TC:O(n)
arr = [1,2,3,4] #output [24,12,8,6]
ans = [1] * len(arr)
# Store right products
for i in range(len(arr)-2, -1, -1):
    ans[i] = ans[i+1] * arr[i+1]
left = 1
# Multiply with left products
for i in range(len(arr)):
    ans[i] *= left
    left *= arr[i]

print(ans)