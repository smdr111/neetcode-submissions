class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_unit = 0
        n = len(heights)
        left,right = 0,n-1

        while left < right:
            if heights[left] <= heights[right]:
                max_unit = max(max_unit,heights[left] * (right-left))
                left += 1
            else:
                max_unit = max(max_unit,heights[right] * (right-left))
                right -= 1
        return max_unit



        