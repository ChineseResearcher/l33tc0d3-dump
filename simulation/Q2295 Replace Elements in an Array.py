# simulation - medium
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        # key ideas:
        # 1) we can maintain a hashmap to update the positions of all distinct integers
        p = {x: i for i, x in enumerate(nums)}

        for x, y in operations:
            i = p[x]
            del p[x]
            p[y] = i
            nums[i] = y

        return nums

nums, operations = [1,2], [[1,3],[2,1],[3,2]]
nums, operations = [1,2,4,6], [[1,3],[4,7],[6,1]]

Solution().arrayChange(nums, operations)