class Solution:
    def isPalindrome(self, s: str) -> bool:
        k = list("".join(c.lower() for c in s if c.isalpha() or c.isnumeric())) 
        
        if k == k[::-1]:
            return True
        return False