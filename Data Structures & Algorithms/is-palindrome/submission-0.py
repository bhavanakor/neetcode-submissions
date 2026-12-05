class Solution:
    def isPalindrome(self, s: str) -> bool:
        string=""
        for ch in range(len(s)-1,-1,-1):
            if s[ch].isalnum():
                string+=s[ch].lower()
        if string==string[::-1]:
            return True
        else:
            return False
        