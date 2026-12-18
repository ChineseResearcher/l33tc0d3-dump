# dp - hard
# pre-compute any number's interpreted sum(s) in range [1, 999] w/o 0 digit
def c(dstr: str) -> list[int]:
    res = set()
    res.add(int(dstr))    
    if len(dstr) == 2:
        res.add(int(dstr[0]) + int(dstr[1]))
    elif len(dstr) == 3:
        res.add(int(dstr[0]) + int(dstr[1:]))
        res.add(int(dstr[:2]) + int(dstr[2]))
        res.add(int(dstr[0]) + int(dstr[1]) + int(dstr[2]))
    return list(res)

S = dict()
for x in range(1, 1000):
    y = str(x)
    if '0' not in y:
        S[y] = c(y)

from functools import cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        
        m, n = len(s1), len(s2)
        # key ideas:
        # 1) solve top-down DP involving two strings, and a variable "diff" tracking
        # how many characters we have matched s1 ahead of s2
        # 2) in case of 0-difference, we have 4 scenarios to move forward in s1 / s2
        def g(s: str) -> dict:
            res, d = dict(), []
            for i in range(len(s)):
                if s[i].isalpha() and d:
                    res[i - len(d)] = ''.join(d)
                    d = []
                if s[i].isnumeric():
                    d.append(s[i])
            if d: res[i - len(d) + 1] = ''.join(d)
            return res

        g1, g2 = g(s1), g(s2)

        @cache
        def f(i: int, j: int, diff: int) -> bool:

            if i == m and j == n:
                return True if diff == 0 else False

            if i == m and diff <= 0:
                return False

            if j == n and diff >= 0:
                return False

            # s1 is ahead, move only in s2
            if diff > 0:
                if s2[j].isalpha():
                    return f(i, j + 1, diff - 1)
                else:
                    j_ = j + len(g2[j])
                    for x in S[g2[j]]:
                        if f(i, j_, diff - x):
                            return True

            # s2 is ahead, move only in s1
            elif diff < 0:
                if s1[i].isalpha():
                    return f(i + 1, j, diff + 1)
                else:
                    i_ = i + len(g1[i])
                    for x in S[g1[i]]:
                        if f(i_, j, diff + x):
                            return True

            else:
                if s1[i].isalpha() and s2[j].isalpha():
                    return f(i + 1, j + 1, diff) if s1[i] == s2[j] else False

                if s1[i].isnumeric() and s2[j].isnumeric():
                    i_, j_ = i + len(g1[i]), j + len(g2[j])
                    for x in S[g1[i]]:
                        for y in S[g2[j]]:
                            if f(i_, j_, diff + x - y):
                                return True 

                if s1[i].isalpha() and s2[j].isnumeric():
                    j_ = j + len(g2[j])
                    for x in S[g2[j]]:
                        if f(i + 1, j_, diff + 1 - x):
                            return True

                if s1[i].isnumeric() and s2[j].isalpha():
                    i_ = i + len(g1[i])
                    for x in S[g1[i]]:
                        if f(i_, j + 1, diff + x - 1):
                            return True

            return False

        return f(0, 0, 0)

s1, s2 = "a5b", "c5b"
s1, s2 = "l123e", "44"
s1, s2 = "internationalization", "i18n"

Solution().possiblyEquals(s1, s2)