# greedy - medium
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        
        # key ideas:
        # 1) observe that after sorting by absolute value, the largest 3 value can be
        # (a) -ve, -ve, -ve
        # (b) -ve, -ve, +ve
        # (c) -ve, +ve, +ve
        # (d) +ve, +ve, +ve
        # 2) regardless of the case, we can make the final product +ve
        
        m1, m2 = float('-inf'), float('-inf')
        # obtain the largest two value by absolute measure
        for x in nums:
            y = abs(x)
            if y > m1:
                m2 = m1
                m1 = y
            elif m2 < y <= m1:
                m2 = y 

        return m1 * m2 * int(1e5)

nums = [0,10,0]
nums = [-5,7,0]
nums = [-4,-2,-1,-3]

Solution().maxProduct(nums)