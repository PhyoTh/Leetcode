import heapq
class MedianFinder:
    '''
    [5, 3, 6, 2, 1]
        ^
    [1, 2, 3, 5, 6] -> median = 3

    left = [-3]
    right = [-5]
    '''
    def __init__(self):
        self.left_heap = [] # max
        self.right_heap = [] # min
    
    def balance_heaps(self): # O(logn)
        diff = len(self.left_heap) - len(self.right_heap)
        
        if diff > 1:
            heapq.heappush(self.right_heap, -heapq.heappop(self.left_heap))
        elif diff < 0:
            heapq.heappush(self.left_heap, -heapq.heappop(self.right_heap))
    
    def addNum(self, num: int) -> None: # O(logn)
        # if self.left_heap and num < -self.left_heap[0]:
        #     heapq.heappush(self.left_heap, -num)
        # elif self.right_heap and num > self.right_heap[0]:
        #     heapq.heappush(self.right_heap, num)
        # else:
        #     heapq.heappush(self.left_heap, -num)

        if not self.left_heap or num < -self.left_heap[0]:
            heapq.heappush(self.left_heap, -num)
        else:
            heapq.heappush(self.right_heap, num)
        
        self.balance_heaps()

    def findMedian(self) -> float: # O(logn)
        length = len(self.left_heap) + len(self.right_heap)
        if length == 0:
            return 0
        
        return -self.left_heap[0] if length % 2 != 0 else (-self.left_heap[0] + self.right_heap[0]) / 2


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()