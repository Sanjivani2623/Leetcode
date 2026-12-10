class Solution:
    def isPalindrome(self, x):
        if x<0:
            return False
        num=list(str(x))
        num.reverse()
        return x == int("".join(num))