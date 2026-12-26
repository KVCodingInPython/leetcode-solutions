class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = [False] * 101
        for b in bulbs:
            res[b] = not res[b]
        
        return [i for i, x in enumerate(res) if x]




