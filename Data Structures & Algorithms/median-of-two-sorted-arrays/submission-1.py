class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        
        half = (len(nums1) + len(nums2)) // 2

        low = 0
        high = len(nums1)

        while (low <= high):
            mid = (low + high) // 2

            cut1 = mid
            cut2 = half - mid

            # largest element on left partition from nums1
            left_1 = nums1[cut1 - 1] if cut1 > 0 else float('-inf')
            
            # smallest element on right partition from nums1
            right_1 = nums1[cut1] if cut1 < len(nums1) else float('inf')

            left_2 = nums2[cut2 - 1] if cut2 > 0 else float('-inf')
            right_2 = nums2[cut2] if cut2 < len(nums2) else float('inf')

            if (left_1 > right_2):
                high = mid - 1
            elif (left_2 > right_1):
                low = mid + 1
            else:
                break
        
        if (len(nums1) + len(nums2)) % 2 == 0:
            return (max(left_1, left_2) + min(right_1, right_2)) / 2
        return min(right_1, right_2)
