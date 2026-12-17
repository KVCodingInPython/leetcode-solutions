
class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        if n <= 2:
            return n

        left = [1] * n
        right = [1] * n

        # Longest arithmetic subarray ending at i
        for i in range(1, n):
            if i == 1 or nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
            else:
                left[i] = 2

        # Longest arithmetic subarray starting at i
        for i in range(n-2, -1, -1):
            if i == n-2 or nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1
            else:
                right[i] = 2

        max_length = max(left)

        # Consider modifying an internal element
        for i in range(1, n-1):

            diff = nums[i+1] - nums[i-1]

            if diff % 2 == 0:
                d = diff // 2

                l = 1
                r = 1

                # Check whether the left side continues with d
                if i >= 2 and nums[i-1] - nums[i-2] == d:
                    l = left[i-1]

                # Check whether the right side continues with d
                if i+2 < n and nums[i+2] - nums[i+1] == d:
                    r = right[i+1]

                max_length = max(max_length, l + 1 + r)

        # Consider modifying an element at the end
        for i in range(1, n):
            max_length = max(max_length, left[i-1] + 1)

        # Consider modifying an element at the beginning
        for i in range(n-1):
            max_length = max(max_length, right[i+1] + 1)

        return min(max_length, n)

        
