class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) == 1:
            return 0

        total_sum = sum(nums)
        left_sum = 0
        right_sum = total_sum

        min_avg_diff = float('inf')
        min_idx = 0

        for i in range(len(nums)):
            left_sum += nums[i]
            right_sum -= nums[i]

            left_avg = left_sum // (i + 1)
            if i == len(nums) - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (len(nums) - i - 1)

            if abs(left_avg - right_avg) < min_avg_diff:
                min_avg_diff = abs(left_avg - right_avg)
                min_idx = i
        
     
        return min_idx
            

            
                
                
            
            

        
