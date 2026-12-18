class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        start = None
        total = 0
        for i in nums:
            if i-1 not in set_nums:
                count = 1
                start = i
                while start + 1 in set_nums:
                    count += 1
                    start += 1
                total = max(count,total)
        return total
                


        
        



        