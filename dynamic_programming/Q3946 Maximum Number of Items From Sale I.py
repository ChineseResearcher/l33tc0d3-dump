# dp - medium
class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:

        n = len(items)
        fmax = lambda a, b: a if a > b else b
        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) for each item's factor, precompute the number of free items
        # to be gained due to divisibility by its factor
        # 2) knapsack DP on all items

        free, cheapest = [0] * n, items[0][1]
        for i, (fac, p) in enumerate(items):
            cheapest = fmin(cheapest, items[i][1])
            for j in range(n):
                if i != j and items[j][0] % fac == 0:
                    free[i] += 1

        # to avoid MLE
        dp = [ [-1] * (budget + 1) for _ in range(n) ]  

        def f(i: int, s: int) -> int:

            if i == n:
                # use the remaining budget to buy the cheapest
                return (budget - s) // cheapest

            if dp[i][s] != -1:
                return dp[i][s]

            res, p = 0, items[i][1]
            # choose item[i]
            if s + p <= budget:
                res = fmax(res, free[i] + 1 + f(i + 1, s + p))

            # skip items[i]
            res = fmax(res, f(i + 1, s))

            dp[i][s] = res
            return res 

        return f(0, 0)

items, budget = [[6,2],[2,6],[3,4]], 9
items, budget = [[2,4],[3,2],[4,1],[6,4],[12,4]], 8

Solution().maximumSaleItems(items, budget)