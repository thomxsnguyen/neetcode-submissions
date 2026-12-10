class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # observations:

        # - variable sliding window
        
        # find the max length of the sliding window that has up to k replacements
        # the amount of char needs to be replaced is length of sliding window - maxFrequency(char) 
        # keep updating left until the amt of characters that needs to be replaced is less or equal to then k, then update maxLength accordingly

        # psuedo code

        # initialize freq, and maxfreq

        # iterate through s
            # add right pointer to freq
            # update maxf

            # if replacement is greater than k,
            # increment l and decerment in freq hashmap

        
        freq = {}
        left = 0
        maxf = 0

        maxLength = 0

        for right in range(len(s)):
            freq[s[right]] = freq.get(s[right], 0) + 1
            maxf = max(maxf, freq[s[right]])

            while right - left + 1 - maxf > k:
                freq[s[left]] -= 1
                left += 1
            
            maxLength = max(maxLength, right - left + 1)
        
        return maxLength
