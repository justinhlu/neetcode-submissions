class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sumDict = {0:1}
        res = 0
        curSum = 0

        for num in nums:
            curSum += num
            diff = curSum - k
            res += sumDict.get(diff, 0)

            sumDict[curSum] = 1 + sumDict.get(curSum, 0)

        return res