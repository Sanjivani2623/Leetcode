class Solution(object):
    def myPow(self, x, n):
        return pow(x,n)
        res = 1.0

        if n < 0:
            x = 1 / x
            n = -n

        while n > 0:
            if n % 2 == 1:
                res *= x

            x *= x
            n //= 2

        return res