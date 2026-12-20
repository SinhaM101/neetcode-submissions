class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sum = 0
        maxSum = nums[0]
        for n in nums:
            sum = max(sum, 0)
            sum += n
            maxSum = max(maxSum, sum)
        return maxSum