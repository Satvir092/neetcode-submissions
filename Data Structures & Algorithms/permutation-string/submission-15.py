class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import defaultdict

        if len(s1) > len(s2):
            return False

        let = defaultdict(int)
        cur = defaultdict(int)

        for letter in s1:
            cur[letter] += 1

        l = 0

        for r in range(len(s2)):

            let[s2[r]] += 1

            if r - l + 1 > len(s1):

                let[s2[l]] -= 1

                if let[s2[l]] == 0:
                    del let[s2[l]]

                l += 1

            if let == cur:
                return True

        return False
        