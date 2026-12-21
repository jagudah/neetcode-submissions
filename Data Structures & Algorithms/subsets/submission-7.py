class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        def backtrack(i, cur):
            if i == len(nums):
                self.res.append(cur.copy())
                return
            cur.append(nums[i])
            backtrack(i+1, cur)
            cur.pop()
            backtrack(i+1, cur)
        backtrack(0, [])
        return self.res