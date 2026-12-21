class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def dist(x,y):
            return ((x**2) + (y**2))**0.5
        
        ans = []
        ret = []
        for i in points:
            heapq.heappush(ans, (dist(i[0], i[1]), [i[0], i[1]]) )
        
        while k > 0:
            ret.append(heapq.heappop(ans)[1])
            k -= 1
        return ret