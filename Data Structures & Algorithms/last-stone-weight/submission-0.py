class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.heap = [-x for x in stones]
        heapq.heapify(self.heap)

        while len(self.heap) > 1:
            y = -heapq.heappop(self.heap)
            x = -heapq.heappop(self.heap)

            if x != y:
                heapq.heappush(self.heap, -(y - x))

        return -self.heap[0] if self.heap else 0

