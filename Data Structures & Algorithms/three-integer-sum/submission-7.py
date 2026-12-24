class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)

        result = []

        for i in range(len(nums)):
            f = i + 1
            l = len(nums) - 1

            while (f < l):
                sum = nums[f] + nums[i] + nums[l]

                if (sum > 0):
                    l -= 1
                
                if (sum < 0):
                    f += 1

                if (sum == 0):
                    if ([nums[i], nums[f], nums[l]] not in result):
                        result.append([nums[i], nums[f], nums[l]])

                    f += 1
                    l -= 1

        return result
            