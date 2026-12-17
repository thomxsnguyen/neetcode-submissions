"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        left, right = 0, 0
        count = 0
        rooms = 0


        start = sorted([i.start for i in intervals])

        end = sorted(i.end for i in intervals)

    
        while left < len(start):
            if start[left] < end[right]:
                count += 1
                left += 1
            else:
                count -= 1
                right += 1
            
            rooms = max(rooms, count)
        
        return rooms