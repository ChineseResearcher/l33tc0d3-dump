# graph - medium
from collections import deque
class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        # key ideas:
        # 1) we could encode the flip decision for all 4 buttons using a bitmask
        # e.g. 0000 represent NET 0 flips for all 4 buttons
        # 2) use BFS + bitmasking to generate the possible set of button states
        # and simulate the final bulb states

        S = (0b0000, 0)
        q, v, p = deque([S]), set([S]), set()
        while q:
            curr_flip_config, cnt = q.popleft()
            if cnt == presses:
                p.add(curr_flip_config)
                continue

            for i in range(4):
                new_flip_config = curr_flip_config ^ (1 << i)
                ns = (new_flip_config, cnt + 1)
                if ns not in v:
                    q.append(ns)
                    v.add(ns)

        ans = set()
        for flip_config in p:
            res = [1] * n # originally turned on
            for i in range(n):
                flip = 0
                if flip_config & (1 << 0):
                    flip += 1
                if (i + 1) % 2 == 0 and flip_config & (1 << 1):
                    flip += 1
                if (i + 1) % 2 == 1 and flip_config & (1 << 2):
                    flip += 1
                if (i % 3) == 0 and flip_config & (1 << 3):
                    flip += 1
                if flip % 2:
                    res[i] ^= 1
            ans.add(''.join(list(map(str, res))))        

        return len(ans)

n, presses = 3, 1
n, presses = 1, 1
n, presses = 2, 1

Solution().flipLights(n, presses)