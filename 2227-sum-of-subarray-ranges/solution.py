class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        range_sum = 0
        for i in range(len(nums)):
            min_val = float('inf')
            max_val = float('-inf')
            for j in range(i, len(nums)):
                max_val = max(max_val, nums[j])
                min_val = min(min_val, nums[j])
                range_sum += max_val - min_val
        
        return range_sum

        
