class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        width = len(matrix[0])
        height = len(matrix)
        low = 0
        high = width * height - 1

        while (low <= high):
            mid = int((low + high) / 2)

            r = int(mid / width)
            c = int(mid % width)

            if (matrix[r][c] > target):
                high = mid - 1
            elif (matrix[r][c] < target):
                low = mid + 1
            else:
                return True
        
        return False