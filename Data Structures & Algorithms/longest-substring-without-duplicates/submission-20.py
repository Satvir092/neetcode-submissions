class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hash_map = {}

        l = 0
        r = 0
        maxi = 0

        while r < len(s):

            if s[r] not in hash_map or hash_map[s[r]] == 0:
                hash_map[s[r]] = 1

            else:

                hash_map[s[r]] += 1

                while hash_map[s[r]] > 1:
                    hash_map[s[l]] -= 1
                    l += 1

            maxi = max(maxi, (r - l) + 1)
            r += 1

        return maxi




        