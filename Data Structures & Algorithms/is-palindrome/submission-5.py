class Solution:
    def isPalindrome(self, s: str) -> bool:
        f = 0
        l = len(s) - 1

        while (f < l):
            while not s[f].isalnum() and f < l:
                f += 1
            
            while not s[l].isalnum() and f < l:
                l -= 1

            if (s[f].lower() != s[l].lower()):
                return False
            
            f += 1
            l -= 1

        
        return True