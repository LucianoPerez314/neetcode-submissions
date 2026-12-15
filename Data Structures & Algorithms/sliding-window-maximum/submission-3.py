class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left, right = 0, k-1
        window = []
        for i in range(right):
            heapq.heappush(window, (-nums[i], i))
        
        while right <= len(nums) - 1:
            heapq.heappush(window, (-nums[right], right))
            # element is out the window but still in the max heap. remove it.
            while len(window) > 0 and (window[0][1] < left or window[0][1] > right): 
                _, _ = heapq.heappop(window)
            # get the max in the window.
            curr_max, idx = heapq.heappop(window)
            res.append(-curr_max)
            # slide window.
            left += 1
            right += 1
            # re-add the max element if it is still in the new window.
            if left <= idx and idx <= right: 
                heapq.heappush(window, (curr_max, idx))
        return res
