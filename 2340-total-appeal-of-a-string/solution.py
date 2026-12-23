class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        memo = {-1:0}
        last_seen = {}

        for i, char in enumerate(s):
            prev = last_seen.get(char, -1)

            memo[i] = memo[i - 1] + (i - prev)
            last_seen[char] = i

        
        return sum(memo.values())
            

            


                



        
