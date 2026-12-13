# dp - hard
class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:

        n = len(nums)
        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) total cost is represented by sum of subarray costs, and for each subarray,
        # the cost contribution = (sum(nums[0...r]) + k * i) * sum(cost[l...r])

        # 2) the first part is the prefix sum involving [0...r] multiplied by sum(cost[l...r]),
        # but notice that this same prefix sum will have to multiply with all possible subarrays
        # in range [l...n-1] no matter how we split [r+1...n-1], so the contribution is
        # sum(nums[0...r]) * sum(cost[l...n-1]), which is deterministic

        # 3) similarly, the remaining cost come from the interaction between k and the sum of costs 
        # for the i-th subarray: notice that by splitting [l...r] as another subarray, every possible
        # subarray in [r+1...n-1] will have an increment of cost by a factor of k, thus by splitting
        # [l...r], we can rearrange the equation to increment dp[l] by sum(cost[l...n-1])

        # 4) combining (2) & (3), we have that by splitting subarray at [l...r], the total
        # contribution can be simplified into (sum(nums[l...r]) + k) * sum(cost[l...n-1])

        # build prefix sum on both "nums" and "cost"
        pf_n, pf_c = [nums[0]], [cost[0]]
        for i in range(1, n):
            pf_n.append(pf_n[-1] + nums[i])
            pf_c.append(pf_c[-1] + cost[i])

        rangeSum = lambda l, r, arr: arr[r] - (arr[l - 1] if l - 1 >= 0 else 0)

        dp = [[float('inf')] * n for _ in range(n)]
        for l in range(n - 1, -1, -1):
            for r in range(n - 1, l - 1, -1):

                # op1: split at nums[r]
                op1 = (
                    rangeSum(l, r, pf_n) + k
                ) * rangeSum(l, n - 1, pf_c) + (dp[r + 1][r + 1] if r + 1 < n else 0)

                # op2: skip nums[r]
                op2 = dp[l][r + 1] if r + 1 < n else float('inf')

                dp[l][r] = fmin(op1, op2)

        return dp[0][0]

nums, cost, k = [3,1,4], [4,6,6], 1
nums, cost, k = [4,8,5,1,14,2,2,12,1], [7,2,8,4,2,2,1,1,2], 7

Solution().minimumCost(nums, cost, k)