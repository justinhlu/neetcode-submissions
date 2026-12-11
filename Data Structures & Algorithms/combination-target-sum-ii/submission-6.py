class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []

        def backtrack(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            if i < 0 or i > len(candidates) - 1 or total > target:
                return
            
            cur.append(candidates[i])
            backtrack(i+1, cur, total + candidates[i])
            cur.pop()
            while i + 1 < len(candidates) and candidates[i+1] == candidates[i]:
                i += 1
            backtrack(i+1, cur, total)
            return
        
        backtrack(0,[],0)
        return res