import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 2:
            x = heapq.heappop_max(stones)
            y = heapq.heappop_max(stones)
            if abs(x-y)!=0:
                heapq.heappush_max(stones, abs(x-y))
            
        if len(stones)==1:
            return stones[0]
        else:
            return abs(stones[1]- stones[0])

