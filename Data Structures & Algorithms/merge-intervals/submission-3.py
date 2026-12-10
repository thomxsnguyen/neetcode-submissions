class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        output = []

        intervals.sort(key=lambda s: s[0])
        
        for s, e in intervals:
            if output and output[-1][1] >= s:
                start, end = output.pop()
                start = min(start, s)
                end = max(end, e)
                output.append((start, end))
            else:
                output.append((s, e))
        return output