class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        res, sol = [], []

        def backtrack(i):
            if i == n:
                res.append(sol[:])
                return
            
            # to choose num[i]
            sol.append(nums[i])
            backtrack(i+1)
            sol.pop()

            # to not choose num[i]
            while i < n-1 and nums[i] == nums[i+1]:
                i+=1
            backtrack(i+1)

        backtrack(0)
        return res

