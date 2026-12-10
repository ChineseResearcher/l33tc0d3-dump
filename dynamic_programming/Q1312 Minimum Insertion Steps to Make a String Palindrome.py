# dp - hard
from functools import cache
class Solution:
    def minInsertions(self, s: str) -> int:

        n = len(s)
        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) partition DP
        # 2) for a subproblem concerning substring s[l...r], if s[l] does not match s[r]:
        # - insert s[l] after r, and move to subproblem (l + 1, r) OR
        # - insert s[r] before l, and move to subproblem (l, r - 1)

        @cache
        def f(l: int, r: int) -> int:

            if l >= r:
                return 0

            if s[l] == s[r]:
                return f(l + 1, r - 1)

            op1 = 1 + f(l + 1, r)
            op2 = 1 + f(l, r - 1)
            return fmin(op1, op2)

        return f(0, n - 1)

s = "mbadm"
s = "zzazz"
s = "leetcode"

Solution().minInsertions(s)