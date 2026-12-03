class Solution:
    def largestRectangleArea(self, heights):
        stack = []
        max_area = 0

        for i, height in enumerate(heights):
            start = i

            while stack and stack[-1][1] > height:
                index, h = stack.pop()

                width = i - index
                area = h * width

                max_area = max(max_area, area)
                start = index

            stack.append((start, height))

        for index, height in stack:
            width = len(heights) - index
            area = height * width
            max_area = max(max_area, area)

        return max_area