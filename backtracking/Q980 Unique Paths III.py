# backtracking - hard
class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:

        m, n = len(grid), len(grid[0])
        # key ideas:
        # 1) backtracking with bitmask used to track visited cells
        # 2) only path that ends in ending square and that with all cells visited
        # exactly once will be considered a valid path

        bitMap, T = dict(), 0
        for r in range(m):
            for c in range(n):
                i = r * n + c
                bitMap[(r, c)] = i
                if grid[r][c] != -1:
                    T |= (1 << i)
                if grid[r][c] == 1:
                    r0, c0 = r, c

        ans = 0
        def f(v: int, r: int, c: int) -> None:
            nonlocal ans
            if grid[r][c] == 2:
                if v == T:
                    ans += 1
                return

            for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    ni = bitMap[(nr, nc)]
                    if grid[nr][nc] != -1 and v & (1 << ni) == 0: # unvisited
                        _ = f(v | (1 << ni), nr, nc)

        _ = f(1 << bitMap[(r0, c0)], r0, c0)
        return ans

grid = [[0,1],[2,0]]
grid = [[1,0,0,0],[0,0,0,0],[0,0,0,2]]
grid = [[1,0,0,0],[0,0,0,0],[0,0,2,-1]]

Solution().uniquePathsIII(grid)