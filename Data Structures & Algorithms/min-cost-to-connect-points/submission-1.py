class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        points = [tuple(p) for p in points]
        frontier = []
        MST_weight = 0
        MST = set()

        # Pick a starting vertex and mark it as visited (in the MST).
        MST.add(points[0])

        # Push its incident edges into a min-heap keyed by edge weight.
        for i in range(1, len(points)):
            edge = (manhattan(points[0], points[i]), points[0], points[i])
            heapq.heappush(frontier, edge)

        while len(MST) < len(points):
            # Pop the minimum-weight edge (u, v). 
            w, u, v = heapq.heappop(frontier)

            # If v is already visited, discard it; 
            if v in MST:
                continue

            #  otherwise add v to the MST, add the edge weight to the total, and push v's unvisited outgoing edges into the heap.
            MST.add(v)
            MST_weight += w
            for p in points:
                if p in MST:
                    continue
                edge = (manhattan(v, p), v, p)
                heapq.heappush(frontier, edge)
        
        # Repeat until all $V$ vertices are in the MST.
        return MST_weight


def manhattan(pi, pj):
    xi, yi = pi
    xj, yj = pj
    return abs(xi - xj) + abs(yi - yj)