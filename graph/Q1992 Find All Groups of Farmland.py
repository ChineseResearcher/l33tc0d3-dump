# graph - medium
from collections import deque
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        m, n = len(land), len(land[0])
        # key ideas:
        # 1) BFS on each farmland group
        # 2) track min / max tuple of coordinate to confirm the top-left / bottom-right

        v, ans = set(), []
        for r0 in range(m):
            for c0 in range(n):
                if land[r0][c0] == 1 and (r0, c0) not in v:
                    v.add((r0, c0))
                    q = deque([(r0, c0)])
                    topLeft, botRight = (m - 1, n - 1), (0, 0)
                    while q:
                        r, c = q.popleft()
                        topLeft = min(topLeft, (r, c))
                        botRight = max(botRight, (r, c))
                        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < m and 0 <= nc < n:
                                if land[nr][nc] == 1 and (nr, nc) not in v:
                                    q.append((nr, nc))
                                    v.add((nr, nc))
                    ans.append(list(topLeft) + list(botRight))

        return ans

land = [[0]]
land = [[1,1],[1,1]]
land = [[1,0,0],[0,1,1],[0,1,1]]

Solution().findFarmland(land)