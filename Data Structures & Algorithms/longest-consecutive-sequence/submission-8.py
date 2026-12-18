class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()

        seq = 1
        cur_seq = 1
        last_num = nums[0]

        for i in range(1, len(nums)):

            if nums[i] - last_num == 1:

                cur_seq += 1

            elif nums[i] - last_num == 0:

                pass

            else:
                
                seq = max(seq, cur_seq)
                cur_seq = 1
            
            last_num = nums[i]

            seq = max(seq, cur_seq)
        
        return seq