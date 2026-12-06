#SC=O(n)  ; TC=O(n)
class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        temp=set()
        for item in nums:
            if item in temp:
                return True
            temp.add(item)
        return False