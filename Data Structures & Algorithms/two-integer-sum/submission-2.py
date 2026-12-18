class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexes = {}

        for idx,val in enumerate(nums):
            diff = target - val
            if diff in indexes:
                return [indexes[diff],idx]
            indexes[val] = idx
        return []
        
        