class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #obeservations:

        #a, b, c is in lecabee because c, a, b {a: 1, b: 1, c: 1}

        if len(s1) > len(s2):
            return False
        
        #freq map for s1

        freq_s1, freq_window = {}, {}

        for s in s1:
            freq_s1[s] = freq_s1.get(s, 0) + 1

        for i in range(len(s1)):
            freq_window[s2[i]] = freq_window.get(s2[i], 0) + 1
        
        left = 0

        if freq_s1 == freq_window:
                return True

        for right in range(len(s1), len(s2)):
            
            
            freq_window[s2[right]] = freq_window.get(s2[right], 0) + 1

            freq_window[s2[left]] -= 1
            
            if freq_window[s2[left]] == 0:
                del freq_window[s2[left]]

            left += 1

            if freq_s1 == freq_window:
                return True

            print(freq_window, freq_s1)


        return False


