class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphanumeric(c):
            return(
                ord("a") <= ord(c) <= ord("z") or 
                ord("A") <= ord(c) <= ord("Z") or 
                ord("0") <= ord(c) <= ord("9")
            )
        # two pointers
        l, r = 0, len(s) -1
        while l < r :
            while l < r and not isAlphanumeric(s[l]):
                l += 1
            while l < r and not isAlphanumeric(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True        
        
