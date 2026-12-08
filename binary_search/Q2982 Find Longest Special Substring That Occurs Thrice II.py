# binary search - medium
from itertools import groupby
from collections import defaultdict
class Solution:
    def maximumLength(self, s: str) -> int:

        fmax = lambda a, b: a if a > b else b
        # key ideas:
        # 1) special substring is made up of 1 char.
        # 2) for all distinct char(s) in "s", record the length(s) of all contiguous
        # segments that are such special substrings
        # 3) binary search for the max. length we can construct special substring for
        # for each distinct char.

        t = defaultdict(list)
        for c, grp in groupby(s):
            t[c].append(len(list(grp)))

        def cnt(k: int, arr: list[int]) -> int:
            '''
            For a given substring length k, count occurrences of length-k
            substrings that could be possibly extracted (early return if cnt >= 3)
            '''
            res = 0
            for x in arr:
                res += fmax(x - k + 1, 0)
                if res >= 3:
                    return res
            return res

        ans = -1
        for c in t.keys():
            l, r = 1, max(t[c])
            while l <= r:
                mid = (l + r) >> 1
                if cnt(mid, t[c]) >= 3:
                    ans = fmax(ans, mid)
                    l = mid + 1
                else:
                    r = mid - 1

        return ans

s = "aaaa"
s = "abcdef"
s = "abcaba"

Solution().maximumLength(s)