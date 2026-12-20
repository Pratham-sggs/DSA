class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        n = len(s)
        for word in words:
            for alphabet in word:
                if idx >= n:
                    return False
                if s[idx] == alphabet:
                    idx += 1
                else:
                    return False
            if idx == len(s):
                return True
        return False
                