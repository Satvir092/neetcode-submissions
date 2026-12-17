class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        output = []

        for num in nums:

            if num in hash_map:

                hash_map[num] += 1

            else:

                hash_map[num] = 1

        i = 0

        for key, value in sorted(hash_map.items(), key = lambda x:x[1], reverse = True):

            if i < k:

                output.append(key)

            else:

                break

            i += 1

        return output





            
        