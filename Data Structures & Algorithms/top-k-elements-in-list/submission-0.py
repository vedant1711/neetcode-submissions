class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n_counter = Counter(nums)
        res = []
        
        for i in range(k):
            max_v = 0
            max_k = 2000

            for key, v in n_counter.items():
                if v > max_v:
                    max_v = v
                    max_k = key
            
            res.append(max_k)
            n_counter.pop(max_k)

        return res

