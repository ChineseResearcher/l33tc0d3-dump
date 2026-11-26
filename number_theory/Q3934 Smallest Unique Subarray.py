# number theory - hard
from collections import defaultdict
class Solution:
    def smallestUniqueSubarray(self, nums: list[int]) -> int:

        n = len(nums)
        M = int(1e9 + 7)
        # key ideas:
        # 1) for a certain window size k, we can apply polynomial hash
        # to the elements in the window: c_0 * b^(k - 1) + c_1 * b^(k - 2) + ... + c_k-1 * b0
        # 2) every time we shift window:
        # - exclude c_0 * b^(k - 1)
        # - multiply entire seq. w/ b
        # - add curr. number
        # 3) use binary search to find the smallest k s.t. there is no duplicate hash

        def isUnique(k: int) -> bool:

            highest_pow = pow(2, k - 1, M)
            # init. the window hash
            c, h, b = defaultdict(int), 0, 2 
            for i in range(k):
                h = (h * b + nums[i]) % M
            c[h] = 1
    
            for i in range(k, n):
                h = (h - nums[i - k] * highest_pow) % M
                h = (h * b + nums[i]) % M
                c[h] += 1

            for v in c.values():
                if v == 1: return True

            return False

        l, r, ans = 1, n, n
        while l <= r:

            mid = (l + r) >> 1
            if isUnique(mid):
                r = mid - 1
                ans = min(ans, mid)
            else:
                l = mid + 1

        return ans

nums = [3,3,3]
nums = [2,1,2,3,3]
nums = [1,1,2,2,1]

Solution().smallestUniqueSubarray(nums)