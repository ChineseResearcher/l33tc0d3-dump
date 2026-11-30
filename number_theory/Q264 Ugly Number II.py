# number theory - medium
import heapq
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        
        searched = set()
        # key ideas:
        # 1) we can use a minheap to simulate the search process for n-th ugly number
        # 2) for every min. element, branch out by multiplying it with 2, 3 and 5 respectively

        minheap = [1]
        while minheap:
            n -= 1
            u = heapq.heappop(minheap)
            if n == 0:
                return u
            # expand from smallest
            for p in [2,3,5]:
                x = u * p
                if x not in searched:
                    heapq.heappush(minheap, x)
                    searched.add(x)

n = 1
n = 10
n = 1690

Solution().nthUglyNumber(n)