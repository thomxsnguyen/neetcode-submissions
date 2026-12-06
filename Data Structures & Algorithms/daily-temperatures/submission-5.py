class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack, output = [], [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                stackIdx, stackT = stack.pop()
                output[stackIdx] = (i - stackIdx)
            stack.append((i, temp))
        return output

