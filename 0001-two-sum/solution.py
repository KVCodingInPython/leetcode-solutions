class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        n = len(nums)
        hash_table = {}

        for i in range(n):
            hash_table[nums[i]] = i
        
        for i in range(n):
            if target - nums[i] in hash_table and hash_table[target - nums[i]] != i:
                return [hash_table[target - nums[i]], i]

        return -1



        
