# prefix sum - medium
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        
        n = len(nums)
        # key ideas:
        # 1) enumerate through indices and maintain prefix / suffix sums
        pfSum, sfSum, minDiff, ans = 0, sum(nums), float('inf'), -1
        for i in range(n):
            pfSum += nums[i]
            sfSum -= nums[i]
            pfAvg = int(pfSum / (i + 1))
            sfAvg = int(sfSum / (n - i - 1)) if n - i - 1 > 0 else 0
            res = abs(pfAvg - sfAvg)
            if res < minDiff:
                minDiff = res
                ans = i

        return ans

nums = [0]
nums = [2,5,3,9,5,3]

Solution().minimumAverageDifference(nums)