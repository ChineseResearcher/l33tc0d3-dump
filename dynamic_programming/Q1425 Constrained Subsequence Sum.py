# dp - hard
from collections import deque
class Solution:
    def constrainedSubsetSum(self, nums: list[int], k: int) -> int:

        n = len(nums)
        fmax = lambda a, b: a if a > b else b
        # key ideas:
        # 1) dp + monotonic queue to maintain sliding window max.
        # 2) note that the sliding window max. is not on nums itself, but
        # on the past dp values
        dp = [None] * n
        dp[0] = nums[0]

        dp_mq, ans = deque([0]), dp[0]
        for i in range(1, n):

            # expired elements
            while dp_mq and dp_mq[0] < i - k:
                dp_mq.popleft()

            # construct best dp val. for subseq. ending at nums[i]
            # op1: continue building from window max.
            c1 = dp[dp_mq[0]] + nums[i]
            # op2: start a new subsequence at nums[i]
            c2 = nums[i]

            best = fmax(c1, c2)
            ans = fmax(ans, best)
            dp[i] = best
            while dp_mq and dp[dp_mq[-1]] < dp[i]:
                dp_mq.pop()
            dp_mq.append(i)

        return ans

nums, k = [-1,-2,-3], 1
nums, k = [10,2,-10,5,20], 2
nums, k = [10,-2,-10,-5,20], 2

Solution().constrainedSubsetSum(nums, k)