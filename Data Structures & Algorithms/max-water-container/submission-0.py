import heapq
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights) - 1
        maxSo = -10000000

        while i != j:
            wid = j - i
            hei = min(heights[i], heights[j])
            maxSo = max(maxSo, wid * hei)

            if heights[i] < heights[j]:
                i += 1
            elif heights[i] >= heights[j]:
                j -= 1

        
        return maxSo