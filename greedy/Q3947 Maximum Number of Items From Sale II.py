# greedy - medium
from functools import cache
from collections import defaultdict
class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:

        n = len(items)
        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) divisor counting for each item's factor
        # 2) discount original item price by half, and set available quantities q based on div_cnt
        # 3) greedily purchase the cheapest items in final selection until budget runs out

        f_cnt = defaultdict(int)
        # record the count of items for each distinct factor
        for x, _ in items:
            f_cnt[x] += 1

        s_fac = sorted(f_cnt.keys(), reverse=True)
        @cache
        def f(x: int) -> int:
            c = f_cnt[x] - 1
            for y in s_fac:
                if y <= x: break
                if y % x: continue
                c += f_cnt[y]
            return c

        div_cnt = [0] * n
        # runs in O(nlogn) due to harmonic series
        for i, (x, _) in enumerate(items):
            div_cnt[i] = f(x)

        # build a final selection of items (with discount considered), recording price, quantities
        final_sel = []
        for i in range(n):
            p = items[i][1]
            final_sel.append((p, float('inf')))
            if div_cnt[i] > 0:
                final_sel.append((p / 2, div_cnt[i]))

        final_sel.sort()

        ans = 0
        for p, q in final_sel:
            if q < float('inf'):
                p = int(2 * p)
            else:
                if p > budget: break
            # purchase k quantities of item of price p
            k = fmin(budget // p, q)
            budget -= k * p
            ans += 2 * k if q < float('inf') else k 

        return ans

items, budget = [[1,6],[2,4],[3,5]], 19
items, budget = [[2,8],[1,10],[6,6],[4,12],[5,20],[5,17]], 35
items, budget = [[2,6],[4,12],[4,9],[4,15],[4,9],[4,9],[4,13]], 51
items, budget = [[3,9],[6,38],[6,37],[6,35],[6,20],[6,30],[6,36],[6,14],[6,61],[6,59],[6,10]], 61

Solution().maximumSaleItems(items, budget)