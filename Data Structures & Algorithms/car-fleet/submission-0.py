class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        hashmap = {}

        for i in range(len(position)):
            hashmap[position[i]] = speed[i]

        hashmap = dict(sorted(hashmap.items(), reverse = True))

        stack = []

        for i in hashmap:
            time_taken = (target - i) / hashmap[i]

            if (stack):
                if (stack[-1] < time_taken):
                    stack.append(time_taken)
            else:
                stack.append(time_taken)

        return len(stack)