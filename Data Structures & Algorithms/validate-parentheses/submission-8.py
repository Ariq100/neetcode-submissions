class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for i in s:
            if (i == '('):
                stack.append(')')
            elif (i == '['):
                stack.append(']')
            elif (i == '{'):
                stack.append('}')
            else:
                if ((len(stack) - 1) < 0):
                    return False
                elif (stack.pop() != i):
                    return False


        if (len(stack) != 0):
            return False
        else:
            return True