class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        set_nums = set(nums)
        n = len(nums)
        
        fst_indx = 0
        for i in range(n):
            if (target - nums[i]) in set_nums:
                fst_indx = i
        
        snd_indx = 0
        for i in range(n):
            if (target - nums[i]) == nums[fst_indx] and i != fst_indx:
                snd_indx = i
        return [snd_indx,fst_indx]

        
        