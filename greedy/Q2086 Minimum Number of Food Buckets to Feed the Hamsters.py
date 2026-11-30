# greedy - medium
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        
        n = len(hamsters)
        # key ideas:
        # 1) greedily feed all hamsters where one bucket adjoins two hamsters to left and right
        # 2) feed the remaining each with a basket
        
        h = []
        for c in hamsters:
            if c == '.':
                h.append(0)
            else:
                h.append(1)

        ans = 0
        # feed adj. 2
        for i in range(1, n - 1):
            if h[i] == 0 and h[i - 1] == 1 and h[i + 1] == 1:
                h[i - 1] = -1
                h[i + 1] = -1
                ans += 1

        for i in range(n):
            if h[i] == 1:
                if (i - 1 >= 0 and h[i - 1] == 0) or (i + 1 < n and h[i + 1] == 0):
                    ans += 1
                else:
                    return -1

        return ans

hamsters = "H..H"
hamsters = ".HHH."
hamsters = ".H.H."

Solution().minimumBuckets(hamsters)