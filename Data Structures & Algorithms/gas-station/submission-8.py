class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1 
        # approach
        # running sum
        # iterate through gas stations. keep a running candidate solution. If it fails we make the next index the running solution.
        # test it at the end. 
        cand_i, remaining = 0, 0
        for i in range(len(gas)):
            remaining = remaining + gas[i] - cost[i]
            if remaining < 0:
                remaining = 0 
                cand_i = (i + 1) % len(gas)

        return cand_i
