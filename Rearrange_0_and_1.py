class Solution:
    def segregate0and1(self, arr):
        pass
# arr[] = [0, 1, 0, 1, 0, 0, 1, 1, 1, 0]
# Output: [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
# Explanation:  After segregation, all the 0's are on the left and 1's are on the right. Modified array will be [0, 0, 0, 0, 0, 1, 1, 1, 1, 1].
# Time Complexity: O(n)
# Auxiliary Space: O(1)


# 2 pointer
# i=0,j=n
# If i=1  and j=0 then swap
# If i = 0 i++
# If j=1 j - -
# Till i<j


class Solution:
    def segregate0and1(self, arr):
        i=0
        j=len(arr)-1
        while i<j:
            if arr[i]==1 and arr[j]==0:
                arr[i]=0
                arr[j]=1
            elif arr[i]==0:
                i+=1
            elif arr[j]==1:
                j-=1
        return arr

arr= [0, 1, 0, 1, 0, 0, 1, 1, 1, 0]

obj=Solution()
print(obj.segregate0and1(arr))