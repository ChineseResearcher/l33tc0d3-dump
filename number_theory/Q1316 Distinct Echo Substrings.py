# number theory - hard
class Solution:
    def distinctEchoSubstrings(self, text: str) -> int:

        n = len(text)
        M = int(1e9 + 7)
        o = lambda c: ord(c) - ord('a') + 1
        # key ideas:
        # 1) enumerate all even lengths up to n
        # 2) for each length k, apply polynomial hash to the 2 contiguous 
        # odd-length subarrays, and check if they match

        def findUnique(k: int) -> set:

            # k is always even
            m = k // 2
            # set base to be +ve and outside [1, 26]
            b = 256
            highest_pow = pow(b, m - 1, M)
            # init. window hash
            res, h0, h1 = set(), 0, 0
            for i in range(m):
                h0 = (h0 * b + o(text[i])) % M
                h1 = (h1 * b + o(text[i + m])) % M
            if h0 == h1:
                res.add(h0)

            for i in range(k, n):
                h0 = (h0 - o(text[i - k]) * highest_pow) % M
                h1 = (h1 - o(text[i - m]) * highest_pow) % M
                h0 = (h0 * b + o(text[i - m])) % M
                h1 = (h1 * b + o(text[i])) % M
                # use hashkey of either partition to represent distinct substring
                if h0 == h1:
                    res.add(h0) 

            return res

        u = set()
        for k in range(2, n + 1, 2):
            u |= findUnique(k)

        return len(u)

text = "abcabcabc"
text = "leetcodeleetcode"

Solution().distinctEchoSubstrings(text)