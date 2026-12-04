class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)

        res, sol = [], []

        def backtrack(i):
            if i == n:
                res.append(sol[:])
                return

            #1 Dont pick nums[i]
            backtrack(i+1)
            # Nothing done so no Undo

            #2 Pick nums[i]
            sol.append(nums[i])
            backtrack(i+1)
            sol.pop() # Undo for 2

        backtrack(0)
        return res