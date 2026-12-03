# graph - hard
from collections import defaultdict, deque
def topoSort(edges: list[tuple[int, int]]) -> list[int]:
    """
    edges: iterable of (u, v), meaning u -> v
    Returns:
        topological ordering of all nodes appearing in edges,
        or empty list if a cycle exists.
    """
    g, indeg, nn = defaultdict(list), defaultdict(int), set()
    for u, v in edges:
        g[u].append(v)
        indeg[v] += 1
        nn.add(u)
        nn.add(v)

    q, o = deque(node for node in nn if indeg[node] == 0), []
    while q:
        u = q.popleft()
        o.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    return o if len(o) == len(nn) else []

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        
        # key ideas:
        # 1) for each ungrouped item we create a pseudo-grouping using the translation
        # n + i, s.t. if item 0 if ungrouped, the pseudo-group for 0 is n
        # 2) perform Kahn's algo (BFS topoSort) on at the group-level first
        # 3) then perform Kahn's algo within each group

        ig = defaultdict(list)
        for i in range(n):
            if group[i] == -1:
                group[i] = n + i
            ig[group[i]].append(i)

        gDAG, iDAG = [], defaultdict(list)

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    iDAG[group[i]].append((j, i))
                else:
                    gDAG.append((group[j], group[i]))

        # perform topoSort at group-level
        g_order = topoSort(gDAG)
        g_set = set(g_order)

        # fail check (1): group ordering has cycle
        if gDAG and not g_order:
            return []

        # complete group-level ordering with remaining untouched groups
        for x in ig.keys():
            if x not in g_set:
                g_order.append(x)

        # use the group-level order to correctly generate item-level ordering
        ans = []
        for x in g_order:
            # entire item group is not involved in DAG
            if not iDAG[x]:
                ans.extend(ig[x])
            else:
                i_order = topoSort(iDAG[x])
                # fail check (2): item ordering has cycle
                if not i_order:
                    return []
                i_set = set(i_order)
                for y in ig[x]:
                    if y not in i_set:
                        i_order.append(y)
                ans.extend(i_order)
                
        return ans

n, m, group, beforeItems = 8, 2, [-1,-1,1,0,0,1,0,-1], [[],[6],[5],[6],[3],[],[4],[]]
n, m, group, beforeItems = 8, 2, [-1,-1,1,0,0,1,0,-1], [[],[6],[5],[6],[3,6],[],[],[]]

Solution().sortItems(n, m, group, beforeItems)