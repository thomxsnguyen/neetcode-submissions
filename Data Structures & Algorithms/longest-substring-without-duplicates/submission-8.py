class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()

        left, length = 0, 0

        for right in range(len(s)):
            while s[right] in charSet and left < right:
                charSet.remove(s[left])
                left += 1
            
            charSet.add(s[right])
            length = max(length, right - left + 1)
        
        return length
