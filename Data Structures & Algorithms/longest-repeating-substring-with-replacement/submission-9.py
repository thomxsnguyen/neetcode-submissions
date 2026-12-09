class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        maxFrequency = 0
        maxLength = 0
        freq_map = {}

        for right in range(len(s)):
            freq_map[s[right]] = freq_map.get(s[right], 0) + 1
            maxFrequency = max(maxFrequency, freq_map[s[right]])

            while right - left + 1 - maxFrequency > k:
                freq_map[s[left]] -= 1
                left += 1
        
            maxLength = max(maxLength, right - left + 1)
        
        return maxLength
