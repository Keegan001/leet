# naive soln, push all elements to a min heap, sorted by position (p[0]**2) + (p[1]**2) 
# this is O(nlogn)
# optimal uses max heap and stores only k values at a time O(nlogk)


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        for p in points:
            heapq.heappush(res,((p[0]**2) + (p[1]**2),p))
        return [heapq.heappop(res)[1] for i in range(k)]