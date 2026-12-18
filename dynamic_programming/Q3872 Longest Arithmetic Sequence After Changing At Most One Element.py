# dp - medium
class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        
        n = len(nums)
        fmax = lambda a, b: a if a > b else b
        # key ideas:
        # 1) DP: build prefix and suffix arithmetic subarray lengths
        # 2) Enumeration: explore each index and potentially extend arithmetic subarray

        dp_pf, dp_sf = [1] * n, [1] * n
        for i in range(1, n):
            dp_pf[i] = 2
            if i - 2 >= 0:
                if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                    dp_pf[i] = 1 + dp_pf[i - 1]

        for i in range(n - 2, -1, -1):
            dp_sf[i] = 2
            if i + 2 < n:
                if nums[i] - nums[i + 1] == nums[i + 1] - nums[i + 2]:
                    dp_sf[i] = 1 + dp_sf[i + 1]

        ans = 1
        for i in range(n):
            if i - 1 >= 0:
                ans = fmax(ans, 1 + dp_pf[i - 1])
            if i + 1 < n:
                ans = fmax(ans, 1 + dp_sf[i + 1])
            if i - 1 >= 0 and i + 1 < n:
                gap = nums[i - 1] - nums[i + 1]
                # gap size needs to be even-length to allow half-split
                if gap % 2 == 0:
                    e = 3
                    if i - 2 >= 0 and (nums[i - 2] - nums[i - 1]) * 2 == gap:
                        e += dp_pf[i - 1] - 1
                    if i + 2 < n and (nums[i + 1] - nums[i + 2]) * 2 == gap:
                        e += dp_sf[i + 1] - 1
                    ans = fmax(ans, e)

        return ans

nums = [1,2,6,7]
nums = [9,7,5,10,1]
nums = [79734,13414,52866,11223,46264,42963]
nums = [45318,41616,88168,34212,96417,26808,23106,67752,15702]

Solution().longestArithmetic(nums)