class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        ans = 0
        while l < r:
            if l < r and heights[l] > heights[r]:
                if ans < heights[r] * (r- l):
                    ans = heights[r] * (r- l)
                r -= 1
            elif l < r and heights[r] > heights[l]:
                if ans < heights[l] * (r - l):
                    ans = heights[l] * (r - l)
                l += 1
            else:
                if ans < heights[l] * (r - l):
                    ans = heights[l] * (r - l)
                elif ans < heights[r] * (r- l):
                    ans = heights[r] * (r- l)
                l += 1
        return ans

        