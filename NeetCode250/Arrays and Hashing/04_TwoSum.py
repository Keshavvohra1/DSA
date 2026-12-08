
# Approach 1: Brute Force
# TC: O(n^2), SC: O(1)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


nums = [3, 4, 5, 6]
target = 7

obj = Solution()
print(obj.twoSum(nums, target))


# Approach 2: HashMap (Dictionary)
# TC: O(n), SC: O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        freq = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            # 1. Check if diff exists
            if diff in freq:

                # 2. Return both indices
                return [freq[diff], i]

            # 3. Store number and its index
            else:
                freq[nums[i]] = i


nums = [1, 2, 3, 3]
target = 6

obj = Solution()
print(obj.twoSum(nums, target))




