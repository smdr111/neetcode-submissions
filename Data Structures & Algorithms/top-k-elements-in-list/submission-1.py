class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        max_heap = [(-freq, num) for num, freq in counts.items()]
        heapq.heapify(max_heap)

        return [heapq.heappop(max_heap)[1] for _ in range(k)]
