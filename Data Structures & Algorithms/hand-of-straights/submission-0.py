class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # edge case: check that hand can be divied up by group size.
        if len(hand) % groupSize != 0:
            return False

        # build frequency table
        count = {}
        for n in hand:
            count[n] = 1 + count.get(n, 0)

        # convert hand to min heap.
        minH = list(count.keys())
        heapq.heapify(minH)

        # see if we can make hands of groupSize starting with the current minimum in the minHeap.
        # we use the frequency table to check if the next one is available.
        while minH:
            first = minH[0]
            for i in range(first, first + groupSize):
                if i not in count:
                    return False
                count[i] -= 1
                if count[i] == 0:
                    if i != minH[0]:
                        return False
                    heapq.heappop(minH)
        return True

        