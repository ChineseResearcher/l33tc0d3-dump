# graph - medium
from collections import defaultdict, deque
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        
        n = len(s)
        # key ideas:
        # 1) use BFS to discover all linked groups
        # 2) record all letters in each group and sort
        # 3) construct the smallest for s[i] according to the group it belongs
        g, l = defaultdict(list), dict()
        for i, j in pairs:
            g[i].append(j)
            g[j].append(i)

        v, p = set(), [-1] * n
        for i in range(n):
            if i not in v:
                q = deque([i])
                v.add(i)
                c = [s[i]]
                p[i] = i
                while q:
                    j = q.popleft()
                    for nb in g[j]:
                        if nb not in v:
                            q.append(nb)
                            v.add(nb)
                            c.append(s[nb])
                            p[nb] = i
                l[i] = sorted(c, reverse=True)

        # construct smallest
        smallest = [''] * n
        for i in range(n):
            smallest[i] = l[p[i]].pop()
        return ''.join(smallest)

s, pairs = "cba", [[0,1],[1,2]]
s, pairs = "dcab", [[0,3],[1,2]]
s, pairs = "dcab", [[0,3],[1,2],[0,2]]

Solution().smallestStringWithSwaps(s, pairs)