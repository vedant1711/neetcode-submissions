class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        nums = candidates
        nums.sort()
        n = len(nums)
        res, sol = [], []

        def backtrack(i, curr_sum):
            if curr_sum == target:
                res.append(sol[:])
                return

            if curr_sum > target or i == n:
                return
            
            #to choose the curr nums[i]
            sol.append(nums[i])
            backtrack(i+1, curr_sum + nums[i])
            sol.pop()
            
            #to not choose the curr nums[i]
            while i<n-1 and nums[i+1] == nums[i]:
                i+=1
            backtrack(i+1, curr_sum)


        backtrack(0,0)
        return res

            