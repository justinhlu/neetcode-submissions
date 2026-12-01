class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            
            l = i+1
            r = len(nums) - 1

            while l < r:
                curSum = nums[i] + nums[l] + nums[r]

                if curSum > 0:
                    r -= 1
                elif curSum < 0:
                    l += 1
                else:
                    newTriplet = [nums[i], nums[l], nums[r]]
                    if newTriplet not in res:
                        res.append(newTriplet)
                    l += 1
                    while l < len(nums) and nums[i] == nums[l]:
                        l += 1
        
        return res
