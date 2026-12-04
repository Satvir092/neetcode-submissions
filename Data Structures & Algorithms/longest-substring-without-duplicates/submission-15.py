class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        from collections import defaultdict

        seen = defaultdict(int)
        maxi = 0
        cur = 0

        l = 0
        r = 0

        while r < len(s):

            if seen[s[r]] < 1:

                seen[s[r]] += 1
                cur += 1

            else:

                while l < r and seen[s[r]] != 0:
   
                    seen[s[l]] -= 1
                    cur -= 1
                    l += 1
            
                seen[s[r]] += 1
                cur += 1

            maxi = max(cur, maxi)

            r += 1

        return maxi

