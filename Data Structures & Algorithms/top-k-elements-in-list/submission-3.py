class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        result = []

        for i in nums:
            if i in hashmap:
                hashmap[i] += 1
            else:
                hashmap[i] = 1

        sorted_nums = sorted(hashmap, key=hashmap.get, reverse=True)[:k]

        i = 0
        for x in sorted_nums:
            result.append(x)
            i += 1
            if (i == k):
                break
            
        return result