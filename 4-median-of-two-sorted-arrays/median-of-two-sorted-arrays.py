class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        n1 = len(nums1)
        n2 = len(nums2)
        if n1 > n2:
            return self.findMedianSortedArrays(nums2, nums1)

        low, high = 0, n1
        left = (n1 + n2 + 1) // 2
        n = n1 + n2

        low, high = 0, n1
        while low <= high:
            mid1 = (low + high) >> 1
            mid2 = left - mid1

            l1, l2 = float("-inf"), float("-inf")
            r1, r2 = float("inf"), float("inf")

            if mid1 < n1:
                r1 = nums1[mid1]
            if mid2 < n2:
                r2 = nums2[mid2]
            if mid1 - 1 >= 0:
                l1 = nums1[mid1 - 1]
            if mid2 - 1 >= 0:
                l2 = nums2[mid2 - 1]

            if l1 <= r2 and l2 <= r1:
                if n % 2 == 1:
                    return float(max(l1, l2))
                return (max(l1, l2) + min(r1, r2)) / 2.0
            elif l1 > r2:
                high = mid1 - 1
            else:
                low = mid1 + 1

        return 0.0



    # Brute Force
    #     merged = []
    #     i = j = 0

    #     while i < len(nums1) and j < len(nums2):
    #         if nums1[i] <= nums2[j]:
    #             merged.append(nums1[i])
    #             i += 1
    #         else:
    #             merged.append(nums2[j])
    #             j += 1

    # # Append whichever array still has elements left
    #     merged.extend(nums1[i:])
    #     merged.extend(nums2[j:])

    #     total = len(merged)
    #     mid = total // 2
    #     if total % 2 == 1:
    #         return float(merged[mid])
    #     return (merged[mid - 1] + merged[mid]) / 2