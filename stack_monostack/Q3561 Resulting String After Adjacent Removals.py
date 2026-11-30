# stack - medium
from collections import defaultdict
A = defaultdict(set)
L = 'abcdefghijklmnopqrstuvwxyz'
for i in range(26):
    a, b = L[i], L[(i + 1) % 26]
    A[a].add(b)
    A[b].add(a)

class Solution:
    def resultingString(self, s: str) -> str:

        # key ideas:
        # 1) we need to remove any consecutive pairs
        # 2) use a stack to simulate the removal process
        st = []
        
        for c in s:
            if st and c in A[st[-1]]:
                st.pop()
            else:
                st.append(c)

        return ''.join(st)

s = "abc"
s = "adcb"
s = "zadb"
s = "fghji"

Solution().resultingString(s)