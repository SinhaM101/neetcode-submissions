class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ana = {}
        bna = {}
        for char in s:
            ana[char] = ana.get(char, 0) + 1
        for char in t:
            bna[char] = bna.get(char, 0) + 1
        return ana == bna
        