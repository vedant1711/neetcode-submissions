class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        pst = []

        for i, t in enumerate(temperatures):
            while pst and t > pst[-1][0]:
                val = pst.pop()
                res[val[1]]=i - val[1]

            pst.append([t,i])
        
        return res
