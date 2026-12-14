class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Whenever you push a new element onto the stack, you first pop any elements that violate the chosen order.
        #Think about what happens to a bar of height h when you reach a shorter bar on the right: h can no longer extend any further right.
        '''
        If you keep a monotonically increasing stack of bar indices (heights increasing from bottom to top), popping a bar at index mid means you just found its right boundary (i), and the new top of the stack after popping is its nearest shorter bar on the left (left). That gives you both bounds to compute the area with heights[mid] as the bottleneck height.
        '''
        stack = []
        max_area = float('inf') * -1
        for i, h in enumerate(heights):
            if not stack:
                stack.append(i)
                continue
                # monotonic property
            while len(stack) > 0 and h < heights[stack[-1]]:
                mid = stack.pop() # bottleneck height
                left = -1
                if len(stack) != 0:
                    left = stack[-1] # left bound of rectangle
                area = heights[mid] * (i - left - 1) # right bound is i
                max_area = max(area, max_area)
            stack.append(i)

        # edge case where right bound is end of the heights array.
        i = len(heights)
        while len(stack) > 0:
            mid = stack.pop()
            left = -1
            if len(stack) != 0:
                left = stack[-1]
            area = heights[mid] * (i - left - 1)
            max_area = max(area, max_area)
        
        return max_area
        
            
            

                

