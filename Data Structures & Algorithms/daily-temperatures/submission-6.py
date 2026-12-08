class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack, output = [], [0] * len(temperatures)

        for idx, temp, in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                dailyIdx, dailyTemp = stack.pop()
                output[dailyIdx] = idx - dailyIdx
            stack.append((idx, temp))
        
        return output