import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = [] # contain tuples of distance and coordinates

        for i in range(len(points)):
            x1, y1 = points[i][0], points[i][1]
            dist = math.sqrt((x1 - 0)**2 + (y1 - 0)**2)

            heapq.heappush_max(heap, (dist, points[i]))

            if len(heap)>k:
                heapq.heappop_max(heap)
        
        print(heap)
        res = [i[1] for i in heap]
        return res