class Solution:
    def getDistance(self, x, y):
        return math.sqrt(pow(x, 2) + pow(y, 2))
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        temp = []
        for i in range(len(points)):
            temp.append([(self.getDistance(points[i][0], points[i][1])), points[i]])
        heapq.heapify(temp)
        while k > 0:
            dist, pt = heapq.heappop(temp)
            res.append(pt)
            k -= 1
        return res