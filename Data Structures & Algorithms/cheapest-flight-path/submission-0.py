class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        lookup = defaultdict(set)
        for flight in flights:
            lookup[flight[0]].add((flight[2], flight[1]))
        # f(n) = cost from source to n + guessed cost from n to dst
        frontier = [(0, 0, src)]
        explored = {}

        while frontier:
            weight, stop, node = heapq.heappop(frontier)

            if (node, stop) in explored:
                continue
            
            explored[(node, stop)] = weight

            if stop <= k:
                for dist, neighbor in lookup[node]:
                    heapq.heappush(frontier, (weight + dist, stop + 1, neighbor))

        min_cost = -1
        for node, stop in explored:
            if node == dst:
                if min_cost == -1:
                    min_cost = explored[(node, stop)]
                else:
                    min_cost = min(min_cost, explored[(node, stop)])


        return min_cost
        