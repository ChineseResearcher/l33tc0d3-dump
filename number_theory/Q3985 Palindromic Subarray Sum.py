# number theory - hard
class Solution:
    def getSum(self, nums: list[int]) -> int:

        n = len(nums)
        M = int(1e9 + 7)
        B = 7 # base for poly-hash
        fmax = lambda a, b: a if a > b else b
        fmin = lambda a, b: a if a < b else b
        # key ideas:
        # 1) binary search + rolling hash checking
        # 2) for a subarray nums[l...r], if it is a palindrome, the forward and backward rolling
        # hash will be matched
        # 3) binary search on the maximum radius of a palindrome for each odd / even centre

        # prefix sum for obtaining segment sum
        pfSum = [nums[0]]
        for i in range(1, n):
            pfSum.append(pfSum[-1] + nums[i])

        rangeSum = lambda l, r: pfSum[r] - (pfSum[l - 1] if l - 1 >= 0 else 0)

        def polyHash(arr: list[int]) -> int:
            '''
            For an integer array, apply polynomial hash, and return the hashed value array
            '''
            h, res = 0, [None] * len(arr) 
            for i in range(len(arr)):
                h = (h * B + arr[i]) % M
                res[i] = h
            return res

        f_hash, b_hash = polyHash(nums), polyHash(nums[::-1])

        def matchHash(cp: int, k: int, isOdd: bool) -> bool:
            '''
            Given a valid radius around a odd (or even) centre index, check if 
            the left and right segment of length k relative to the centre matches in hash
            '''
            # corresponding index in the reversed array
            cp_rev = n - cp - 1
            rh = (f_hash[cp + k] - f_hash[cp] * pow(B, k, M)) % M
            if isOdd:
                lh = (b_hash[cp_rev + k] - b_hash[cp_rev] * pow(B, k, M)) % M
                return lh == rh
            else:
                lh = b_hash[cp_rev - 1 + k]
                if cp_rev - 1 >= 0:
                    lh -= b_hash[cp_rev - 1] * pow(B, k, M)
                lh %= M
                return lh == rh

        # pruning (1): start searching from middle and ripple out
        def boc(l: int, r: int) -> list[int]:
            center = (l + r) / 2
            return sorted(range(l, r + 1),
                        key=lambda x: (abs(x - center), x))

        def bs(l: int, r: int, isOdd: bool) -> int:
            res = 0
            while l <= r:
                mid = (l + r) >> 1
                if matchHash(i, mid, isOdd):
                    res = fmax(res, rangeSum(i - mid + (1 if not isOdd else 0), i + mid))
                    l = mid + 1
                else:
                    r = mid - 1
            return res

        ans = 0
        # odd-centre scan
        for i in boc(0, n - 1):
            ans = fmax(ans, nums[i]) # length-1 palindrome
            # pruning (2): odd-centre has to observe "...aba..." to start with
            if i - 1 >= 0 and i + 1 < n and nums[i - 1] != nums[i + 1]:
                continue

            l, r = 1, fmin(i, n - i - 1)
            if rangeSum(i - r, i + r) < ans:
                continue
            ans = fmax(ans, bs(l, r, True))

        # even-centre scan
        for i in boc(0, n - 2):
            if nums[i] != nums[i + 1]:
                continue
            ans = fmax(ans, nums[i] + nums[i + 1]) # length-2 palindrome

            l, r = 2, fmin(i + 1, n - i - 1)
            if rangeSum(i - r + 1, i + r) < ans:
                continue
            ans = fmax(ans, bs(l, r, False))

        return ans

nums = [1000]
nums = [10,10]
nums = [1,2,3,4,5]
nums = [1,2,3,2,1,5,6]
nums = [7,1,2,1,7,3,4,3,4]

Solution().getSum(nums)