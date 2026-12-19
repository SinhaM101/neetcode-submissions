class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i, num in enumerate(nums):
            compliment = target - num
            if compliment in nums[i+1:]:
                return [i, nums.index(compliment, i+ 1)]
