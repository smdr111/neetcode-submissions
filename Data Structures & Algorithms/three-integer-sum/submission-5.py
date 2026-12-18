class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        if nums[0] > 0:
            return []

        ans  = []
        for i in range(n):
            if i != 0 and nums[i] == nums[i-1]:
                continue
            l = i + 1
            r = n - 1
            target = -nums[i]
            while l < r:
                total = nums[l] + nums[r]
                if target == total:
                    ans.append([nums[i],nums[l],nums[r]])
                    l += 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
                elif target > total:
                    l += 1
                else:
                    r -= 1
        return ans
                    









        