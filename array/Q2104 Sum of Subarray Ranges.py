# array - medium
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        n = len(nums)
        # key ideas:
        # 1) for each subarray [l...r], track min / max
        ans = 0
        for l in range(n):
            minn = maxx = nums[l]
            for r in range(l, n):
                if nums[r] > maxx:
                    maxx = nums[r]
                if nums[r] < minn:
                    minn = nums[r]
                ans += maxx - minn

        return ans

nums = [1,2,3]
nums = [1,3,3]
nums = [4,-2,-3,4,1]

Solution().subArrayRanges(nums)