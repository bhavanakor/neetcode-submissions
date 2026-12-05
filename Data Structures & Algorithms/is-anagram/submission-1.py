from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts=Counter(s)
        countt=Counter(t)
        if len(s)!=len(t):
            return False
        for char in counts:
            if char not in countt or counts[char]!=countt[char]:
                return False
        else:
            return True

        