class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []

        pre = 1
        for i in nums:
            result.append(pre)
            pre = pre * i

        post = 1
        for x in range(len(nums) - 1, -1, -1):
            result[x] = result[x] * post
            post = post * nums[x]

        return result