class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sTotal = dict()
        tTotal = dict()
        for char in s:
            if char in sTotal:
                sTotal[char] = sTotal[char] + 1
            else:
                sTotal[char] = 1
        for char in t:
            if char in tTotal:
                tTotal[char] = tTotal[char] + 1
            else:
                tTotal[char] = 1
        
        return sTotal == tTotal

