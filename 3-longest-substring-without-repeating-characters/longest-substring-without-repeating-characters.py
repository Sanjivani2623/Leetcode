class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        #sliding window + hashmap
        left=0
        seen={}
        longest=0

        for right in range(len(s)):
            c=s[right]
            if c in seen and seen[c]>=left:
                left=seen[c]+1
            seen[c]=right
            longest=max(longest,right-left+1)
            
        return longest