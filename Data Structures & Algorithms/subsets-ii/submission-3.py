class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        def dfs(i, subset):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            subset.append(nums[i])
            dfs(i+1, subset)
            while i + 1 < len(nums) and nums[i+1] == nums[i]:
                i += 1
            subset.pop()
            dfs(i+1, subset)
            return
        
        dfs(0, [])
        return res