# number theory - medium
import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) binary search on [1, 2 * 1e9] s.t. there are exactly n ugly numbers
        # up to and including target itself
        # 2) we can count using inclusion-exclusion for the 3 divisors mentioned
        a, b, c = sorted((a,b,c,))

        # pre-compute the LCM(s) of different groupings
        a_b, a_c, b_c = math.lcm(a, b), math.lcm(a, c), math.lcm(b, c)
        a_b_c = math.lcm(a, b, c)

        def cnt_ugly(k: int) -> int:
            o1 = (k // a) + (k // b) + (k // c)
            o2 = (k // a_b) + (k // a_c) + (k // b_c)
            o3 = k // a_b_c
            return o1 - o2 + o3

        l, r = 1, 2 * int(1e9)
        ans = r
        while l <= r:

            mid = (l + r) >> 1
            res = cnt_ugly(mid)
            if res >= n:
                r = mid - 1
                if res == n:
                    ans = fmin(ans, mid)
            else:
                l = mid + 1

        return ans

n, a, b, c = 3, 3, 2, 5
n, a, b, c = 4, 2, 3, 4
n, a, b, c = 5, 2, 11, 13

Solution().nthUglyNumber(n, a, b, c)