
class Solution(object):
    def minimumAverageDifference(self, nums):
        total = sum(nums)
        left = 0
        mindiff = float('inf')
        result = 0
        n = len(nums)

        for i in range(n):
            left += nums[i]
            right = total - left

            Lavg = left // (i + 1)
            Ravg = right // (n - i - 1) if i < n - 1 else 0

            diff = abs(Lavg - Ravg)

            if diff < mindiff:
                mindiff = diff
                result = i

        return result
