# dp - hard
from functools import cache
from itertools import combinations
class Solution:
    def minNumberOfSemesters(self, n: int, relations: list[list[int]], k: int) -> int:

        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) bitmask DP, tracking taken courses
        # 2) each recursion represents one semester
        # 3) use backtracking to generate possible take combinations when number 
        # of available courses to take exceeds k

        preReq = {i: 1 for i in range(1, n + 1)}
        for u, v in relations:
            preReq[v] |= (1 << u)

        T = (1 << (n + 1)) - 1

        @cache
        def f(taken: int) -> int:

            if taken == T:
                return 0

            canTake = []
            for nn in range(1, n + 1):
                if (1 << nn) & taken == 0:
                    x = preReq[nn]
                    if x == 1 or x & taken == x:
                        canTake.append(nn)

            # take all
            if len(canTake) <= k:
                ntaken = taken
                for nn in canTake:
                    ntaken |= (1 << nn)
                return 1 + f(ntaken)
            
            # explore combinations to take
            else:
                res = float('inf')
                for combo in combinations(canTake, k):
                    ntaken = taken
                    for nn in combo:
                        ntaken |= (1 << nn)
                    res = fmin(res, 1 + f(ntaken))
                return res 

        return f(1)

n, relations, k = 4, [[2,1],[3,1],[1,4]], 2
n, relations, k = 5, [[2,1],[3,1],[4,1],[1,5]], 2

Solution().minNumberOfSemesters(n, relations, k)