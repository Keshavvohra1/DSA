# ⭐ Approach 1 TC->O(nlogn) SC-> O(n)

'''
arr = [1, 3, 4, 5]
arr2 = [2, 4, 6, 8] 
for ele in arr:
    arr2.append(ele)
print(sorted(arr2))
'''

#Approach 2 TC->O(n) SC-> O(n)
arr = [1, 3, 4, 5]
arr2 = [2, 4, 6]

i, j = 0, 0
c = []

# Merge both sorted arrays
while i < len(arr) and j < len(arr2):
    if arr[i] < arr2[j]:
        c.append(arr[i])
        i += 1
    else:
        c.append(arr2[j])
        j += 1

# Add remaining elements of arr
while i < len(arr):
    c.append(arr[i])
    i += 1

# Add remaining elements of arr2
while j < len(arr2):
    c.append(arr2[j])
    j += 1

print("Merged array:", c)

# Put first part back into arr
for i in range(len(arr)):
    arr[i] = c[i]

# Put remaining part back into arr2
for j in range(len(arr2)):
    arr2[j] = c[len(arr) + j]

print("arr :", arr)
print("arr2:", arr2)