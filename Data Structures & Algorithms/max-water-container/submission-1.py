class Solution:
    def maxArea(self, heights: List[int]) -> int:
        largest_vol = []

        f = 0
        l = len(heights) - 1
        largest = 0

        while (f < l):
            w = l - f
            h = min(heights[l], heights[f])

            volume = h * w

            if (volume > largest):
                largest = volume
            
            if (heights[f] < heights[l]):
                f += 1
            elif (heights[l] <= heights[f]):
                l -= 1
            
        return largest