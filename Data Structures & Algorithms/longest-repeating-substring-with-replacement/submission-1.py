class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l = 0 
        freq = {} 
        res = 0
        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1
            max_val = max(freq.values())

            if ((r-l +1) - max_val ) <= k:
                res = max(res, r - l + 1)
            else:
                freq[s[l]] -= 1
                l += 1

        return res
            




        