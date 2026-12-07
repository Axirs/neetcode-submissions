class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        length = len(nums)
        for i in range(length-2):
            if i > 0 and nums[i] ==nums[i - 1]:
                continue
            if nums[i] > 0:
                break
            l, r = i+1, length - 1
            while l < r:
                current = nums[l] + nums[r] + nums[i]
                if l < r and current > 0:
                    r -= 1
                elif l < r and current < 0:
                    l += 1
                elif l < r and current == 0:
                    res.append([nums[l], nums[r], nums[i]])
                    l +=1 
                    r -=1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1

        return res