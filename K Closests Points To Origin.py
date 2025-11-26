# naive soln, push all elements to a min heap, sorted by position (p[0]**2) + (p[1]**2) 
# this is O(nlogn)
# optimal uses max heap and stores only k values at a time O(nlogk)

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []        
        for x, y in points:
            dist = -(x*x + y*y) # Negate for Max-Heap simulation
            heapq.heappush(heap, (dist, [x, y]))
            
            # If heap grows larger than k, remove the farthest point
            if len(heap) > k:
                heapq.heappop(heap)
        
        # Return the points (index 1 of the tuple)
        return [pair[1] for pair in heap]