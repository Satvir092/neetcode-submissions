class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxi = 0

        while l < r:

            cur_area = (r - l) * min(heights[l], heights[r])

            maxi = max(cur_area, maxi)

            if heights[l] > heights[r]:

                r -= 1

            else:

                l += 1

        return maxi


        