# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        left = 0
        right = n

        while (True):
            mid = (left + right) // 2

            if (guess(mid) == 0):
                return mid

            elif (guess(mid) == 1):
                left = mid + 1

            else:
                right = mid - 1


class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:

        sorted_potions = sorted(potions)
        result = []

        for i in range(len(spells)):
            left = 0
            right = len(potions) - 1
            
            spell_val = spells[i]

            while (left <= right):
                mid = (left + right) // 2
                mid_value = sorted_potions[mid] * spell_val

                if (mid_value >= success):
                    right = mid - 1
                else:
                    left = mid + 1
            
            result.append(len(sorted_potions) - left)

        return result


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        left = 0
        right = len(nums) - 1

        # edge case
        if (len(nums) == 1):
            return left
        if (nums[left] > nums[left + 1]):
            return left
        if (nums[right] > nums[right - 1]):
            return right

        while (left <= right):
            # base case
            if (left == right):
                return left

            # recursive case
            mid = (left + right) // 2
            mid_value = nums[mid]

            # if left is greater, meaning that there is local max on left
            if (mid - 1 >= 0):
                if (nums[mid - 1] > mid_value):
                    right = mid - 1
                    continue

            # if right is greater, meaning that there is local max on right
            if (mid + 1 <= len(nums) - 1):
                if (nums[mid + 1] > mid_value):
                    left = mid + 1
                    continue

            # when nothing is satisfied, current is max
            return mid



import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def hours_needed(array, banana_per_hour):
            hours = 0

            for val in array:
                hours += math.ceil(val / banana_per_hour)

            return hours

        left = 1
        right = max(piles)

        while (left <= right):
            # base case
            if (left == right):
                return left

            mid = (left + right) // 2
            hour_need = hours_needed(piles, mid)

            if (hour_need <= h):
                right = mid

            else:
                left = mid + 1



class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        
        def binary_search(left, right):
            mid_index = (left + right) // 2
            mid_element = nums[mid_index]

            # base case
            if (left > right):
                return left
            if (target == mid_element):
                return mid_index

            # recursive step
            if (mid_element > target):
                result = binary_search(left, mid_index - 1)
            else:
                result = binary_search(mid_index + 1, right)

            return result

        return binary_search(0, len(nums) - 1)
        


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        left = 0
        right = len(matrix) - 1

        while (left <= right):
            mid = (left + right) // 2

            if (matrix[mid][0] <= target):
                left = mid + 1

            else:
                right = mid - 1

        row_index = left - 1

        if (row_index < 0):
            return False

        row = matrix[row_index]
        left = 0
        right = len(row) - 1

        while (left <= right):
            mid = (left + right) // 2

            if (row[mid] == target):
                return True

            elif (row[mid] <= target):
                left = mid + 1
            
            else:
                right = mid - 1

        return False



class Solution:
    def search(self, nums: list[int], target: int) -> int:

        left = 0
        right = len(nums) - 1

        while (left <= right):

            mid = (left + right) // 2

            if (nums[mid] == target):
                return mid

            if (nums[left] <= nums[mid]):

                if (nums[left] <= target < nums[mid]):
                    right = mid - 1

                else:
                    left = mid + 1

            # when right is sorted
            else:

                if (nums[mid] < target <= nums[right]):
                    left = mid + 1

                else:
                    right = mid - 1

        return -1

            

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def binarySearch(findLeft):

            left = 0
            right = len(nums) - 1
            index = -1

            while (left <= right):

                mid = (left + right) // 2

                if (nums[mid] < target):
                    left = mid + 1

                elif (nums[mid] > target):
                    right = mid - 1

                else:
                    index = mid

                    if (findLeft):
                        right = mid - 1
                    else:
                        left = mid + 1

            return index

        return [binarySearch(True), binarySearch(False)]