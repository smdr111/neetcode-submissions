class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1]
        k = 1
        for i in range(n-1):
            k *= nums[i]
            prefix.append(k)
        
        suffix = [1]
        j = 1
        for i in range(n-1,0,-1):
            j *= nums[i]
            suffix.append(j)
        
        for i in range(n):
            nums[i] = prefix[i] * suffix[n-1-i]
        return nums
        


        










        