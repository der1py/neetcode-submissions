class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1

        while (low <= high):
            mid = int((low + high) / 2)

            if (nums[mid] > nums[high]):
                low = mid + 1
            else:
                if ((mid - 1 >= 0 and nums[mid] < nums[mid - 1])
                    or (mid == 0)):
                        break
                high = mid - 1

        
        return nums[mid]
            
