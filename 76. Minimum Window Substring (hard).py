# SOLUTION 1
# ------------------ O(N+M) TC ----------- O(1) SC --------

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq = {}
        missing = len(t)
        win = ""
        win_len = float("inf")

        if len(t) > len(s):
            return ""
        
        for char in t:
            freq[char] = freq.get(char, 0)+1

        l, r = 0, 0
        while l <= r and r < len(s):
            
            if freq.get(s[r], 0) > 0:
                missing -= 1
            
            freq[s[r]] = freq.get(s[r], 0)-1
                

            while missing == 0:
                curr_len = r - l + 1
                if curr_len < win_len:
                    win = s[l:r+1]
                    win_len = curr_len
                    
                freq[s[l]] = freq.get(s[l], 0)+1
                if freq.get(s[l], 0) > 0:
                    missing += 1
                l += 1
            r += 1

        return win 
            
