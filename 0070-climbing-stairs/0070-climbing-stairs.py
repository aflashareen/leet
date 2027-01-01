class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 2:
            return n
        a = 1
        b = 2
        count = 2
        while (n > count):
            c = a + b
            a = b
            b = c
            count += 1
        return b