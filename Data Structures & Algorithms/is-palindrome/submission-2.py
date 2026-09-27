class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = len(s) - 1
        f = 0

# if not (ord('A') <= ord(s[l]) <= ord('Z') or ord('a') <= ord(s[l]) <= ord('0') or (ord('0') <= ord(s[l]) <= ord('1'))):
# l = len(s) - 2

        while (f < l):
            while not s[l].isalnum():
                l -= 1
                if (l < 0):
                    return True
            while not s[f].isalnum():
                f += 1
                if(f > len(s)):
                    return True

            if (s[f].lower() != s[l].lower()):
                print(1)
                return False
            
            f += 1
            l -= 1

        print(0)
        return True