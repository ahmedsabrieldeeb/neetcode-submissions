class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        l = len(s)
        if l % 2 != 0: ## length is odd
            return False
        
        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        
        for ch in s:
            if ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:
                stack.append(ch)
        
        return not stack