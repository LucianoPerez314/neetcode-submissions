class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) <= len(nums2):
            A, B = nums1, nums2
        else:
            A, B = nums2, nums1

        m, n = len(A), len(B)
        total = m + n
        half = (total + 1) // 2

        low, high = 0, m
        while low <= high:
            i = (low + high) // 2
            j = half - i

            A_left = float("-inf") if i == 0 else A[i - 1]
            A_right = float("inf") if i == m else A[i]
            B_left = float("-inf") if j == 0 else B[j - 1]
            B_right = float("inf") if j == n else B[j]

            if A_left <= B_right and B_left <= A_right:
                if total % 2 == 1:
                    return float(max(A_left, B_left))
                return (max(A_left, B_left) + min(A_right, B_right)) / 2.0
            elif A_left > B_right:
                high = i - 1
            else:
                low = i + 1

        raise ValueError("Input arrays were not sorted.")

