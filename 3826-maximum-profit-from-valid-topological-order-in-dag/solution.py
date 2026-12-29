class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prerequisites = [0] * n
        total = 0 
        indegree = [0] * n
        # Compute all valid topological orders
        for u, v in edges:
            prerequisites[v] |= (1 << u)
    

        dp = [-float('inf')] * (1 << n)
        dp[0] = 0

        full_mask = (1 << n) - 1

        for mask in range(1 << n):
            
            if dp[mask] == -float('inf'):
                continue
            
            position = mask.bit_count() + 1

            remaining = ((1 << n) - 1) ^ mask
            while remaining:
                bit = remaining & -remaining
                node = bit.bit_length() - 1
                remaining ^= bit

                if (mask & prerequisites[node]) == prerequisites[node]:
                    new_mask = mask | bit

                    new_profit = dp[mask] + score[node] * position

                    dp[new_mask] = max(dp[new_mask], new_profit)
                
        return dp[full_mask]
    
        
