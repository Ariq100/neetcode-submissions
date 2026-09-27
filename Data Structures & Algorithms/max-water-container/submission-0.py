class Solution:
    def maxArea(self, heights: List[int]) -> int:
        f = 0;
        l = len(heights) - 1
        max_volume = 0

        while (f < l):
            w = l - f
            h = min(heights[f], heights[l])

            volume = w * h

            if (volume > max_volume):
                max_volume = volume

            if(heights[f] > heights[l]):
                l = l - 1
            elif (heights[f] < heights[l]):
                f = f + 1
            else:
                l -= 1

        return max_volume