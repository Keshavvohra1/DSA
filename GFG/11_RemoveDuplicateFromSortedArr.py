#TC:O(n) SC:O(n)
'''
arr=[1,1,1,2,3,4]#6
i=1
c=[arr[0]]
while i<len(arr):
    if arr[i-1]!=arr[i]:
        c.append(arr[i])
    i+=1
print(c)
'''

#TC:O(n) SC:O(1)
arr = [1, 1, 1, 2, 3, 4]

if not arr:
    quit()

i = 1
idx = 1

while i < len(arr):
    if arr[idx - 1] != arr[i]:
        arr[idx] = arr[i]
        idx += 1
    i += 1

print(arr[:idx])