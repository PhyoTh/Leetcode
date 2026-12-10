class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        rooms = []
        
        for start, end in intervals:
            found = False

            for i in range(len(rooms)):
                if rooms[i][-1] <= start:
                    rooms[i].append(end)
                    found = True
                    break
            
            if not found:
                rooms.append([end])

        return len(rooms)