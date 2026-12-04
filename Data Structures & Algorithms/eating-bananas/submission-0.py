class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def can_eat(k):
            count = h
            for i in range(len(piles)):
                d = -(-piles[i]//k)
                count -= d
                if count < 0:
                    return False
            return True

        l, r = 1, max(piles)

        while(l<=r):
            m = (l+r)//2
            if can_eat(m):
                r = m - 1
            else:
                l = m + 1
        
        return l
        