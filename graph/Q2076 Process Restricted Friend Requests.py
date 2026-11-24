# graph - hard
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))  
        self.rank = [1] * n           

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x != root_y:
            if self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x
            elif self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y
            else:
                self.parent[root_y] = root_x
                self.rank[root_x] += 1

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        
        # key ideas:
        # 1) we apply dsu as so to ascertain whether person A and B can become
        # friends even though they are not directly on restrictions
        # 2) build dsu to capture the friends circle, and check for indirect
        # violations by enumerating through all restrictions provided, and test for dsu connection

        dsu = UnionFind(n)
        def f(u: int, v: int) -> bool:
            r_u, r_v = dsu.find(u), dsu.find(v)
            for a, b in restrictions:
                r_a, r_b = dsu.find(a), dsu.find(b)
                if (r_u == r_a and r_v == r_b) or (r_u == r_b and r_v == r_a):
                    return True
            return False
        
        ans = []
        for u, v in requests:
            # search for violations
            if f(u, v):
                ans.append(False)
                continue

            # otherwise, safe to connect
            dsu.union(u, v)
            ans.append(True)

        return ans

n, restrictions, requests = 3, [[0,1]], [[0,2],[2,1]]
n, restrictions, requests = 3, [[0,1]], [[1,2],[0,2]]
n, restrictions, requests = 5, [[0,1],[1,2],[2,3]], [[0,4],[1,2],[3,1],[3,4]]

Solution().friendRequests(n, restrictions, requests)