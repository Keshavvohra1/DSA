class Solution:
    def mostFreqEle(self, arr):
        freq = {}

        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        ans = None
        maxFreq = 0

        for num, count in freq.items():
            if count > maxFreq or (count == maxFreq and (ans is None or num > ans)):
                ans = num
                maxFreq = count

        return ans
    
arr=[1, 2, 2, 2, 4, 4, 4, 4, 4, 1]
s1=Solution()
print(s1.mostFreqEle(arr))
arr1=[1, -5, 8, 1]
s2=Solution()
print(s2.mostFreqEle(arr1))
arr2=[3, 0, 0, 3, 8]
s3=Solution()
print(s3.mostFreqEle(arr2))