class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        nums_positions = dict()
        for i in range(len(nums)):
            if nums[i] not in nums_positions:
                nums_positions[nums[i]] = i


        for i in range(len(operations)):
                num_to_replace = operations[i][0]
                num = operations[i][1]
                num_to_replace_idx = nums_positions[num_to_replace]
                nums[num_to_replace_idx] = num
                nums_positions[num] = num_to_replace_idx

        
        return nums
                
                

        
