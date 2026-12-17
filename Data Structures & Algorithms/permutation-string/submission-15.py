class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        freq_s1, freq_s2 = {}, {}

        for i in range(len(s1)):
            freq_s1[s1[i]] = freq_s1.get(s1[i], 0) + 1
            freq_s2[s2[i]] = freq_s2.get(s2[i], 0) + 1
        
        if freq_s1 == freq_s2:
            return True
        
        left = 0
        for right in range(len(s1), len(s2)):
            freq_s2[s2[left]] -= 1

            if freq_s2[s2[left]] <= 0:
                del freq_s2[s2[left]]

            left += 1
            freq_s2[s2[right]] = freq_s2.get(s2[right], 0) + 1

            if freq_s2 == freq_s1:
                return True

        print(freq_s2, freq_s1)
        return False


