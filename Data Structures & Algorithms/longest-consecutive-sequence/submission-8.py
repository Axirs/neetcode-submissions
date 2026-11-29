class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        numset = set(nums)
        for num in set(nums):
            if (num - 1) not in numset:
                curr = num
                length = 1
                while (curr + 1) in numset:
                    length += 1
                    curr += 1
                if length > longest:
                    longest = length
        return longest
        