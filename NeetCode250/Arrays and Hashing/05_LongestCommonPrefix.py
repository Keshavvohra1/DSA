# SC: O(1) TC:O(n*m)
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        result=""
        for i in range(len(strs[0])):
            for ele in strs:
                if i >= len(ele) or ele[i] != strs[0][i]:
                    return result
            result+=ele[i]
        return result


strs = ["bamg","bat","bag","bank","band"]
obj1=Solution()
print(obj1.longestCommonPrefix(strs))
