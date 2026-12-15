class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left, right = 0, k-1
        window = []
        for i in range(right):
            heapq.heappush(window, (-nums[i], i))
        
        while right <= len(nums) - 1:
            heapq.heappush(window, (-nums[right], right))
            while len(window) > 0 and (window[0][1] < left or window[0][1] > right): # element is out the window but still in the max heap.
                _, _ = heapq.heappop(window)
            # print(window)
            curr_max, idx = heapq.heappop(window)
            res.append(-curr_max)
            left += 1
            right += 1
            if left <= idx and idx <= right:
                heapq.heappush(window, (curr_max, idx))
        return res
