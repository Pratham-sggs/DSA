class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hashmap = {}
        result = []
        for i in bulbs:
            if i not in hashmap :
                hashmap[i] = 1
            else:
                hashmap[i] += 1
        for key, val in hashmap.items():
            if val % 2 == 1:
                result.append(key)
        return sorted(result)