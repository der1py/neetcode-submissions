class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # l = 0, r = 0
        # in each window, you want to count the most frequent element
        # and replace everything else. So when the sum of everything
        # else greater than k, then you move left pointer
        # gg fucking ez how do i suddenly see it now after
        # being stuck for like 2 pomos back in august

        l = 0
        r = 0
        longest = 0

        freq = [0] * 26
        freq[ord(s[0]) - ord('A')] = 1
        while (l <= r and r < len(s)):
            most_freq = 'A'
            most_freq_ct = 0

            for i in range(26):
                if (freq[i] > most_freq_ct):
                    most_freq_ct = freq[i]
                    most_freq = chr(freq[i])
            
            other_ct = (r - l + 1) - most_freq_ct
            
            if (other_ct > k):
                freq[ord(s[l]) - ord('A')] -= 1
                l += 1
            else:
                longest = max(longest, other_ct + most_freq_ct)
                r += 1
                if r < len(s):
                    freq[ord(s[r]) - ord('A')] += 1
        
        return longest

        