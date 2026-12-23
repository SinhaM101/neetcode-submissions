class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        toOpen = {'}': '{', ')': '(', ']': '['}

        for c in s:
            if c in toOpen:
                if stack and stack[-1] in toOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False