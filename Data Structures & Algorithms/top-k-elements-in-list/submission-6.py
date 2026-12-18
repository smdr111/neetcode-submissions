class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for i in nums:
            counts[i] = counts.get(i,0) + 1
        
        freqs = [[] for _ in range(len(nums) + 1)]

        for key,val in counts.items():
            freqs[val].append(key)

        res = []
        for i in range(len(freqs)-1,0,-1):
            for j in freqs[i]:
                res.append(j)
                if len(res) == k:
                    return res

