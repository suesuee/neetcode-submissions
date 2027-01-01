class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0

        for num in numsSet:
            if (num-1) not in numsSet:
                len = 1

                while num + len in numsSet: 
                    len += 1
                
                longest = max(longest, len)

        return longest
