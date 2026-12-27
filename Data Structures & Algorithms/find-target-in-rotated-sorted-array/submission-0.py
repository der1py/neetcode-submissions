class Solution:
    def rotate(self, i, nums, rotation) -> int:
        return i + rotation if i + rotation < len(nums) else i + rotation - len(nums)

    def search(self, nums: List[int], target: int) -> int:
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

        low = 0
        high = len(nums) - 1
        rotation = mid

        while (low <= high):
            mid = int((low + high) / 2)

            if (nums[self.rotate(mid, nums, rotation)] < target):
                low = mid + 1
            elif (nums[self.rotate(mid, nums, rotation)] > target):
                high = mid - 1
            else:
                return self.rotate(mid, nums, rotation)
        
        return -1
