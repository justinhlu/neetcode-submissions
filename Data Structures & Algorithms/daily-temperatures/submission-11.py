class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack and stack[-1][1] < temperatures[i]:
                day, temp = stack.pop()
                res[day] = i - day
            
            stack.append((i, temperatures[i]))
        
        return res
