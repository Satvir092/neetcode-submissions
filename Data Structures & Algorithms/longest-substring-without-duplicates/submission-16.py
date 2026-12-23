class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hmap = {}

        l = 0
        r = 0

        maxi = 0

        while r < len(s):

            if s[r] not in hmap:

                hmap[s[r]] = 1

            else:

                hmap[s[r]] += 1

                while hmap[s[r]] > 1:

                    hmap[s[l]] -= 1
                    l += 1

            maxi = max(r - l + 1, maxi)

            r += 1

        return maxi




        