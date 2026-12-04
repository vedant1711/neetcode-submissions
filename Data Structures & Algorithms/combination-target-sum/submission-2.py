class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)

        res, sol = [], []

        def backtrack(i, curr_sum):
            if curr_sum == target:
                res.append(sol[:])
                return
            elif curr_sum > target or i == n:
                return

            #To not choose that number and go to next number
            backtrack(i+1, curr_sum)

            #To choose that number:
            sol.append(nums[i])
            backtrack(i, curr_sum + nums[i])
            sol.pop()

        backtrack(0,0)

        return res