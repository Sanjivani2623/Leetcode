class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        h={}
        for i in range(len(nums)):
            h[nums[i]]=i
        
        for i in range(len(nums)):
            targ= target - nums[i]

            if targ in h and h[targ]!=i:
                return [i,h[targ]]
        return None