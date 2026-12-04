class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_a = 0

        i,j = 0, len(heights) - 1

        while(i<j):
            area = (j-i) * min(heights[j], heights[i])
            max_a = max(max_a, area)

            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1
        return max_a

        