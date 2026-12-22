class Solution:
    def isPalindrome(self, s: str) -> bool:
        formats = []
        for letter in s:
            if letter.isalnum():
                formats.append(letter.lower())
        left = 0
        right = len(formats) -1
        
        while left < right:
            if formats[left] != formats[right]:
                return False    
            left += 1
            right -= 1
        return True
        
        
        

        