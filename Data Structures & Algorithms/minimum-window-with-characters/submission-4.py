class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq_s = {}
        freq_t = {}

        for c in t:
            freq_t[c] = freq_t.get(c, 0) + 1
        
        l = 0
        r = 0

        shortest_l = 0
        shortest_r = len(s) - 1
        shortest_len = len(s)
        soln_found = False

        freq_s[s[0]] = 1

        valid_chars = 0
        last_moved = 1 # 0 is l, 1 is r

        while (l <= r and r < len(s)):
            
            if (last_moved == 1):
                if (freq_t.get(s[r], 0) <= freq_s.get(s[r], 0)):
                    if (freq_s.get(s[r], 0) - freq_t.get(s[r], 0) == 0):
                        valid_chars += 1
            else:
                if (freq_t.get(s[l - 1], 0) > freq_s.get(s[l - 1], 0)):
                    if (freq_s.get(s[l - 1], 0) - freq_t.get(s[l - 1], 0) < 1):
                        valid_chars -= 1
            
            valid = (valid_chars == len(freq_t))
            
            if valid:
                soln_found = True
                if (r - l + 1 <= shortest_len):
                    shortest_l = l
                    shortest_r = r
                    shortest_len = r - l + 1
                freq_s[s[l]] -= 1
                l += 1
                last_moved = 0
            else:
                r += 1
                if (r < len(s)):
                    freq_s[s[r]] = freq_s.get(s[r], 0) + 1
                last_moved = 1

        
        ans = ""
        if not soln_found:
            return ans
        
        ans = s[shortest_l:shortest_r + 1]

        return ans
