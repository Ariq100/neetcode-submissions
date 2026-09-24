class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {')' : '(', ']' : '[', '}' : '{'}

        for item in s:
            if item in hashmap:
                if stack and stack[-1] == hashmap[item]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(item)
                
        return True if not stack else False

