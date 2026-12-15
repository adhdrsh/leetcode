def anagram(s,t):
    if len(s)!=len(t):
        return False
    return sorted(s)==sorted(t)

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return anagram(s,t)