class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # [1,2,1] -> prefix = [1, 2, 1], suffix = [2, 1, 1]
        n = len(nums)
        if n <= 2:
            return n

        prefix = [1] * n
        suffix = [1] * n

        for i in range(1, len(nums)):
            if nums[i] >= nums[i - 1]:
                prefix[i] = prefix[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suffix[i] = suffix[i + 1] + 1

        max_length = max(prefix)

        # Replacing elements now after pre-computing prefix and suffix arrays
        for i in range(n):
            if i == 0:
                max_length = max(max_length, 1 + suffix[i + 1])
            
            elif i == n - 1:
                max_length = max(max_length, prefix[i - 1] + 1)
            
            else:
                if nums[i - 1] <= nums[i + 1]:
                    max_length = max(max_length, prefix[i - 1] + 1 + suffix[i + 1])

                max_length = max(max_length, prefix[i - 1] + 1)

                max_length = max(max_length, suffix[i + 1] + 1)

        return max_length
            


            

                



        
        
    # [1,2,3] -> [1] -> [1,2] 2 >= 1, so continue -> [1,2,3] 3 >= 2 so continue 
    # []
        
