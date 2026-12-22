# dp - hard
class Solution:
    def minimumFinishTime(self, tires: list[list[int]], changeTime: int, numLaps: int) -> int:
        
        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) suppose the optimal regime is to use k tires, where each tire is in-service
        # for a contiguous time segment, then we can first find out for i laps, what will
        # be the minimum time cost (excl. changeTime) if a tire is used throughout

        # 2) to deduce (1), first shrink our search space by only keeping the smallest "f"
        # for each "r", then we sort (r, f) in ascending order

        # 3) starting from the smallest r with the smallest f, greedily fill in the 
        # best time cost found for i laps and terminate early if it's worse off

        # 4) solve O(numLaps^2) DP with pre-computed best segment time costs  

        minF = dict()
        for f, r in tires:
            if r not in minF:
                minF[r] = f
            minF[r] = fmin(minF[r], f)

        r_f = []
        for r, f in minF.items():
            r_f.append((r, f))
        r_f.sort()

        minTime = [float('inf')] * (numLaps + 1) # 1-indexed
        for r, f in r_f:
            c, p = f, 1
            while True:
                if p > numLaps:
                    break
                if c >= minTime[p]: # greedy pruning
                    break
                minTime[p] = c
                c += f * pow(r, p)
                p += 1

        dp = [None] * (numLaps + 1) # 1-indexed
        dp[0] = 0

        for i in range(1, numLaps + 1):
            dp[i] = minTime[i]
            for j in range(1, i):
                dp[i] = fmin(dp[i], changeTime + minTime[i - j] + dp[j])

        return dp[numLaps]

tires, changeTime, numLaps = [[2,3],[3,4]], 5, 4
tires, changeTime, numLaps = [[1,10],[2,2],[3,4]], 6, 5

Solution().minimumFinishTime(tires, changeTime, numLaps)