class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        integers = {}

        for num in nums:
            if num not in integers:
                integers[num] = 0
            else:
                integers[num] += 1

        sorted_ints = sorted(integers.items(), key = lambda x:x[1], reverse = True)
        output = []
        for key, value in sorted_ints:
            if k > 0:
                output.append(key)
            else:
                break
            k -= 1
        return output








            
        