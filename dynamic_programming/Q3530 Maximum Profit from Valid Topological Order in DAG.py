# dp - hard
from functools import cache
from collections import defaultdict
class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:

        if not edges: return sum((i + 1) * sorted(score)[i] for i in range(n))
        
        fmax = lambda a, b: a if a > b else b
        # key ideas:
        # 1) given a DAG, use backtracking to store all pre-requisites for each node
        # 2) graph DP + pre-requisite satisfaction check

        g = defaultdict(list)
        for u, v in edges:
            g[u].append(v)

        indeg0 = set([i for i in range(n)])
        for u, v in edges:
            indeg0.discard(v)

        preReq = {i: 0 for i in range(n)}
        def bt(prevMask: int, curr: int) -> None:
            nonlocal preReq
            preReq[curr] |= prevMask
            for child in g[curr]:
                _ = bt(prevMask | (1 << curr), child)

        for nn in indeg0:
            _ = bt(0, nn)

        T = (1 << n) - 1
        @cache
        def f(visited: int, pos: int) -> int:

            if visited == T:
                return 0

            res = float('-inf')
            for i in range(n):
                if visited & (1 << i) == 0:
                    # pre-requisites all satisfied
                    if preReq[i] & visited == preReq[i]:
                        res = fmax(res, (pos + 1) * score[i] + f(visited | (1 << i), pos + 1))

            return res

        return f(0, 0)

n, edges, score = 3, [[0,1],[0,2]], [1,6,3]
n, edges, score = 3, [[0,1],[0,2],[1,2]], [61902,56599,31791]
n, edges, score = 22, [], [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22]

Solution().maxProfit(n, edges, score)