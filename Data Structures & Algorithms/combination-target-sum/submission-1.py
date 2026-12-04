class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)

        res, sol = [], []

        def backtrack(i):
            if sum(sol) == target:
                res.append(sol[:])
                return
            elif sum(sol) > target or i == n:
                return

            #To not choose that number and go to next number
            backtrack(i+1)

            #To choose that number:
            sol.append(nums[i])
            backtrack(i)
            sol.pop()

        backtrack(0)

        return res