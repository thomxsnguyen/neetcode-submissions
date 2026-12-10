class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        output = []

        for s, e in intervals:
            if e < newInterval[0]:
                output.append((s, e))

        for i in range(len(output), len(intervals)):
            if intervals[i][0] <= newInterval[1]:
                newInterval[0] = min(intervals[i][0], newInterval[0])
                newInterval[1] = max(intervals[i][1], newInterval[1])
        
        output.append(newInterval)

        for i in range(len(output) - 1, len(intervals)):
            if newInterval[1] < intervals[i][0]:
                output.append((intervals[i][0], intervals[i][1]))
        
        
        return output
        
        


        


        