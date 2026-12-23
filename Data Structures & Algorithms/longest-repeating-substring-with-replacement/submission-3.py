class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import defaultdict

        hmap = defaultdict(int)
        cl = {}
        maxi = 0

        l = 0
        r = 0

        while r < len(s):

            hmap[s[r]] += 1

            while (r - l + 1) - max(hmap.values()) > k:

                hmap[s[l]] -= 1
                l += 1

            maxi = max(r - l + 1, maxi)

            r += 1

        return maxi

            




        