class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hashmap = {}
        for i in s:
            if i in hashmap:
                hashmap[i] += 1
            else:
                hashmap[i] = 1
        if len(hashmap) <= k:
            return 0
        values = sorted(hashmap.values())
        diff = len(hashmap) - k
        answer = 0
        while diff:
            answer += values[diff-1]
            diff -= 1
        return answer