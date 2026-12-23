class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda i : i[0])
        print(intervals)
        output = [intervals[0]]
        count = 0
        for start, end in intervals[1:]:
            lastEnd = output[-1][1]

            if start < lastEnd: # there is overlap
                output[-1][1] = min(lastEnd, end)
                count += 1
            else:
                output.append([start, end])
        return count