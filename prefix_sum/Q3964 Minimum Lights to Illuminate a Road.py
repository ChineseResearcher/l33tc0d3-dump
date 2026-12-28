# prefix sum - medium
class Solution:
    def minLights(self, lights: list[int]) -> int:
        
        n = len(lights)
        # key ideas:
        # 1) build a diff array based on lights position
        # 2) iterate through diff. array to simulate illumination at each position with prefix sum
        # 3) track size of each contiguous dark segment
        diff = [0] * n
        for i in range(n):
            if lights[i] > 0:
                v = lights[i]
                diff[max(i - v, 0)] += 1
                if i + v + 1 < n:
                    diff[i + v + 1] -= 1
        
        light_cnt, dark_length, ans = 0, 0, 0
        for x in diff:
            light_cnt += x
            if light_cnt > 0:
                if dark_length > 0:
                    ans += (dark_length + 3 - 1) // 3 # ceiling division
                    dark_length = 0 # reset
            else:
                dark_length += 1

        if dark_length > 0:
            ans += (dark_length + 2) // 3

        return ans

lights = [0,0,0,0]
lights = [0,0,0,2,0]

Solution().minLights(lights)