from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        l = 0
        max_f = 0
        res = 0
        for r, c in enumerate(s):
            freq[c] += 1
            if max_f < freq[c]:
                max_f = freq[c]

            if r - l + 1 - max_f > k:
                freq[s[l]] -= 1
                l += 1
            elif res < r - l + 1:
                res = r - l + 1
        return res
