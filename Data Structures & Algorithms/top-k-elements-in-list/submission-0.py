class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        rec = defaultdict(int)
        buckets = [[] for _ in range(n + 1)]

        for el in nums:
            rec[el] += 1
        
        for num, count in rec.items():
            buckets[count].append(num)
        
        result = []
        for count in range(n, 0, -1):
            for num in buckets[count]:
                result.append(num)
                if len(result) == k:
                    return result

        return result
       