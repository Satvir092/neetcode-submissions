class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []

        for i in range(len(nums)):

            l = i + 1
            r = len(nums) - 1

            while l < r:

                c_sum = nums[i] + nums[l] + nums[r]

                if c_sum == 0:

                    cur = sorted([nums[i], nums[l], nums[r]])

                    if cur not in output:

                        output.append(cur)

                    l += 1
                    r -= 1

                elif c_sum < 0:

                    l += 1

                else: 

                    r -= 1

        return output



        