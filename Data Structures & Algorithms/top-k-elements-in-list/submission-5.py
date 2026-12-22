class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        hash_map = {}
        output = []

        for num in nums:

            if num not in hash_map:

                hash_map[num] = 1

            else:

                hash_map[num] += 1

        for key, value in sorted(hash_map.items(), key = lambda x: x[1], reverse=True):

            if k > 0:

                output.append(key)
                k -= 1

        return output








            
        