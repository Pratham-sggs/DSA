class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in range(0, len(s)):
            if stack and abs(ord(stack[-1]) - ord(s[i])) % 24 == 1:
                stack.pop()
                continue
            stack.append(s[i])
        return "".join(stack)

