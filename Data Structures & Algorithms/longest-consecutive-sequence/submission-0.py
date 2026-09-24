class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
            list_of_num = set(nums)
            longest = 0

            for i in nums:
                if (i - 1) not in list_of_num:
                    length = 0
                    while (i + length) in list_of_num:
                        length += 1

                    longest = max(longest, length)

            return longest