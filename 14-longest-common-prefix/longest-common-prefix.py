class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        min_len=300
        for i in strs:
            if len(i)<min_len:
                min_len=len(i)
        i=0
        while i < min_len:
            for s in strs:
                if s[i]!=strs[0][i]:
                    return s[:i]
            i=i+1
    
        return strs[0][:i]
        