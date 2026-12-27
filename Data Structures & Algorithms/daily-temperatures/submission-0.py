class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [-1 for i in range(len(temperatures))]
        top = -1

        for i in range(len(temperatures) - 1, -1, -1):
            if (top >= 0):
                while(temperatures[stack[top]] <= temperatures[i]):
                    stack.pop()
                    top -= 1

                    if (top < 0):
                        break

                if (top >= 0):
                    index = stack.pop()
                    result[i] = index - i
                    stack.append(index)
                    stack.append(i)
                    top += 1
                else:
                    result[i] = 0
                    stack.append(i)
                    top += 1
            else:
                result[i] = 0
                stack.append(i)
                top += 1

        return result