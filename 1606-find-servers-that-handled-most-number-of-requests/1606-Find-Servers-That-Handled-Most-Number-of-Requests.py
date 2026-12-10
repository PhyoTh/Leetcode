import heapq
class Solution:
    def busiestServers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:
        free = list(range(k))
        busy = [] # heapq (end_time, server_id)
        count = [0 for _ in range(k)]

        for i, (start, duration) in enumerate(zip(arrival, load)):
            while busy and busy[0][0] <= start:
                _, server_id = heapq.heappop(busy)
                virtual_id = i + (server_id - i) % k
                heapq.heappush(free, virtual_id)
            
            if not free:
                continue
            
            server_id = heapq.heappop(free)
            heapq.heappush(busy, (start + duration, server_id % k))
            count[server_id % k] += 1
        
        max_count = max(count)
        return [s for s, c in enumerate(count) if c == max_count]