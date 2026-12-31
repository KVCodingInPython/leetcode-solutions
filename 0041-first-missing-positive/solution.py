class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        counter = 1
        nums.sort()

        n = len(nums)
        for i in range(n):
            if nums[i] > 0 and nums[i] > counter:
                return counter
            
            elif nums[i] < counter:
                continue
                
            elif nums[i] > 0:
                counter += 1
            
        return counter

 


            
        
        
