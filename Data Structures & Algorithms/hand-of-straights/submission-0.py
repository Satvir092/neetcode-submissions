class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        from collections import defaultdict

        if len(hand) % groupSize != 0:
            return False

        hash_map = defaultdict(int)

        hand.sort()

        for val in hand:
            hash_map[val] += 1

        totals = 0

        for val in hand:

            if hash_map[val] > 0:

                first = val

                c_size = groupSize

                while c_size > 0:

                    if hash_map[first] == 0:
                        return False

                    hash_map[first] -= 1

                    first += 1

                    c_size -= 1

                totals += 1

        return totals == len(hand) // groupSize




        