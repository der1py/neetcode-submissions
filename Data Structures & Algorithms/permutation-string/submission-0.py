class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # count freq of all chars in s1
        # sliding window, count freq
        # if the freq matches return true
        # else return false

        freq1 = [0] * 26
        freq2 = [0] * 26

        for i in range(len(s1)):
            freq1[ord(s1[i]) - ord('a')] += 1
        
        l = 0
        r = 0

        freq2[ord(s2[0]) - ord('a')] = 1

        len_s1 = len(s1)
        len_s2 = len(s2)

        # i also need to not use len(s2) here to not make it n^2?
        while (l <= r and r < len_s2):
            if (freq1 == freq2):
                return True

            # using len(s1) here would make the shit n^2 right
            if (r - l + 1 >= len_s1):
                freq2[ord(s2[l]) - ord('a')] -= 1
                l += 1
            else:
                r += 1
                if (r < len_s2):
                    freq2[ord(s2[r]) - ord('a')] += 1
                

        return False

        