class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # UCS algorithm
        # change times to a mao
        neighbors = defaultdict(set)
        for u, v, t in times:
            neighbors[u].add((v, t))
        explored = {}
        # frontier is priority queue
        # priority = known length of path from source to current node
        frontier = [(0, k)]
        while frontier:
            priority, curr = heapq.heappop(frontier)

            if curr in explored:
                explored[curr] = min(explored[curr], priority)
                continue
            else:
                explored[curr] = priority

            for neighbor, time in neighbors[curr]:
                heapq.heappush(frontier, (time + priority, neighbor))

        print(explored)
        # edge case where we did not reach every node
        for i in range(1, n+1):
            if i not in explored:
                return -1

        # return highest cost.
        return max(explored.values())