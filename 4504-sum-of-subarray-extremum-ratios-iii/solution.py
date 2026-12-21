class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:

        # Floor of min/max of any number can be either 0 (if min < max) and either 1 (if min == max)
        sum_extremum_ratios = 0
        streak = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                streak += 1
            else:
                sum_extremum_ratios += (streak * (streak + 1)) // 2
                streak = 1

        sum_extremum_ratios += (streak * (streak + 1)) // 2
        return sum_extremum_ratios
        

