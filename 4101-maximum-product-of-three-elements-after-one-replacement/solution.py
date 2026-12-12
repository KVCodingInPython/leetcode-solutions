class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mx = 0
        mx2 = 0
        for i in range(len(nums)):
            num = abs(nums[i])
            if num > mx:
                mx2 = mx
                mx = num
            
            elif num > mx2:
                mx2 = num
          
        
        return mx * mx2 * 100000


                
