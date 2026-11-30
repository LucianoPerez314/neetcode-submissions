class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # let interval of a letter be the index of the first and last occurence of that letter in the substring. 
        # if two intervals overlap for letters they must be in the same substrings, otherwise they must be in different substrings.

        # build the intervals map.
        intervals = {}
        for i in range(len(s)):
            if s[i] not in intervals:
                intervals[s[i]] = (i, i)
            else:
                intervals[s[i]] = (intervals[s[i]][0], i)

        intervals = list(intervals.values())
        heapq.heapify(intervals)

        print(intervals)

        res = []
        # merge overlapping intervals to find the length of the merged interval
        cinterval = None
        while intervals:
            interval = heapq.heappop(intervals)
            if cinterval == None: # if no merged interval just make the current interval the merged interval
                cinterval = interval
            elif overlap(cinterval, interval): # if they overlap merge the two intervals
                s1, e1 = cinterval
                s2, e2 = interval
                cinterval = (min(s1, s2), max(e1, e2))
            else:
                # add the merged interval length to res.
                res.append(cinterval[1] - cinterval[0] + 1)
                cinterval = interval
                print(res)

        if cinterval != None:
            res.append(cinterval[1] - cinterval[0] + 1)
            cinterval = None
            print(res)

        return res

        


def overlap(interval1, interval2):
    
    s1, e1 = interval1
    s2, e2 = interval2
    print(interval1, interval2, not (s1 > e2 or s2 > e1))
    return not (s1 > e2 or s2 > e1)