class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # observations:
        
        # maintaining a frequency window, variable-fixed 
        # as we iterate through the string, we check to see if incoming is in the frequency,
        
        # if so we decerement the length and delete the character from the hashtable

        # e.g. z x y z x y z

        # ht: {z: 1}, length = 1
        # ht: {z: 1, x: 1} length is 2
        # ht {z: 1, x: 1, y: 1}, length is 3
        # incoming is z, delete z from ht {z: 1, x: 1, y: 1}
        
        left, length = 0, 0

        freq_window = set()

        for right in range(len(s)):
            while s[right] in freq_window:
                freq_window.remove(s[left])
                left += 1

            freq_window.add(s[right])
            length = max(length, right - left + 1)
        return length