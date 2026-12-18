# dp - medium
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
        n = len(nums)
        fmax = lambda a, b: a if a > b else b
        # key ideas:
        # 1) DP: use forward / backward scan to build non-desc / non-asc lengths across indices 
        # 2) Enumeration: for each index, test three modifications:
        # - extend LNDS ending at i - 1
        # - extend LNDS starting at i + 1
        # - if nums[i + 1] >= nums[i - 1], combine both extensions

        dp_non_desc, dp_non_asc = [1] * n, [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                dp_non_desc[i] = dp_non_desc[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                dp_non_asc[i] = dp_non_asc[i + 1] + 1

        ans = 1
        for i in range(n):
            if i - 1 >= 0:
                ans = fmax(ans, dp_non_desc[i - 1] + 1)
            if i + 1 < n:
                ans = fmax(ans, dp_non_asc[i + 1] + 1)
            if i - 1 >= 0 and i + 1 < n and nums[i + 1] >= nums[i - 1]:
                ans = fmax(ans, dp_non_desc[i - 1] + 1 + dp_non_asc[i + 1])

        return ans

nums = [8,-8]
nums = [3,-4,-2]
nums = [1,2,3,1,2]
nums = [2,2,2,2,2]

Solution().longestSubarray(nums)