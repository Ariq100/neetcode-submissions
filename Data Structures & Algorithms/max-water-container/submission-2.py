class Solution:
    def maxArea(self, heights: List[int]) -> int:
        f = 0
        l = len(heights) - 1
        largest = 0

        while (f < l):
            w = l - f
            h = min(heights[f], heights[l])

            volume = h * w

            if(volume > largest):
                largest = volume

            if(heights[l] > heights[f]):
                f += 1
            elif (heights[l] <= heights[f]):
                l -= 1
            
        return largest