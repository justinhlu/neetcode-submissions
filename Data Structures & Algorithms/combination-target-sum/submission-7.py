class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(index, cur, total):
            if index > len(nums)-1 or total > target:
                return
            if total == target:
                res.append(cur.copy())
                return
            
            cur.append(nums[index])
            backtrack(index, cur, total + nums[index])
            cur.pop()
            backtrack(index+1, cur, total)

            return
        
        backtrack(0, [], 0)
        return res