class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0

        # Monotonically increasing stack (non-decreasing heights)
        # Each entry stores (leftmost reachable index, bar height)
        stack = collections.deque()

        # Iterate through each bar in the histogram
        for i, h in enumerate(heights):

            # Initially, the current bar starts at its own index
            start = i

            # A shorter bar prevents taller bars from extending further right
            while stack and stack[-1][1] > h:

                # Pop a taller bar and retrieve its leftmost reachable index
                index, height = stack.pop()

                # Calculate its maximum area:
                # width = current index - leftmost reachable index
                # The current shorter bar is not included
                area = height * (i - index)
                maxArea = max(maxArea, area)

                # The current shorter bar can extend leftward
                # to the starting index of the popped taller bar
                start = index

            # Store the current bar with its leftmost reachable index
            # All remaining bars in the stack are no taller than h
            stack.append((start, h))

        # The remaining bars never encountered a shorter bar to their right
        # Therefore, they can extend to the end of the histogram
        for i, h in stack:

            # i represents the leftmost index this bar can extend to
            # Width = total number of bars - leftmost reachable index
            areaToLeft = h * (len(heights) - i)
            maxArea = max(maxArea, areaToLeft)

        return maxArea