class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        s = [0] * (n + 1) # Prefix sum of nums
        c = [0] * (n + 1) # Prefix sum of cost
        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]
        
        f = [0] * (n + 1) # Minimum total cost of partitioning the first n + 1 elements
        for i in range(1, n + 1):
            f[i] = min(f[j] + s[i] * (c[i] - c[j]) + k * (c[n] - c[j]) for j in range(i))
        
        return f[n]
        
