class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        array = [[0], [0], ['a','b','c'], ['d','e','f'], ['g','h','i'], ['j','k','l'], ['m','n','o'], ['p','q','r','s'], ['t','u','v'], ['w','x','y','z']]

        def backtrack(index, path):
            # base case
            if (len(path) == len(digits)):
                s = "".join(path[:])
                result.append(s)
                return

            for letter in digits_array[index]:
                path.append(letter)

                backtrack(index + 1, path)

                path.pop()

        digits_array = []
        result = []

        for val in digits:
            int_num = int(val)
            digits_array.append(array[int_num])

        backtrack(0, [])

        return result



class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]: 
        array = [0,1,2,3,4,5,6,7,8,9]
        result = []

        def backtrack(index, path):
            #base case
            if (len(path) == k):
                if (sum(path) == n):
                    result.append(path[:])
                return
            if (index >= len(array)):
                return

            #include this index number
            path.append(array[index])
            backtrack(index + 1, path)

            path.pop()

            #not include this number
            backtrack(index + 1, path)

        backtrack(1, [])
        return result


class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:

        def backtrack(start, path):
            if (len(path) == k):
                result.append(path[:])
                return
                
            for i in range(start, n+1):
                path.append(i)

                backtrack(i + 1, path)

                path.pop()
          
        result = []
        backtrack(1, [])

        return result
            


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:

        result = []

        def backtrack(path, choices):
            
            # base case
            if (len(path) == len(nums)):
                result.append(path.copy())
                return
            
            for num in choices:

                path.append(num)

                new_choices = choices.copy()
                new_choices.remove(num)
                
                backtrack(path, new_choices)

                path.pop()

        backtrack([], nums.copy())

        return result



class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        def backtrack(path, start):

            summ = sum(path)

            if (summ == target):
                result.append(path[:])
                return

            if (summ > target):
                return 

            for i in range(start, len(candidates)):

                path.append(candidates[i])

                backtrack(path, i)

                path.pop()

        result = []
        backtrack([], 0)

        return result
        



class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        
        result = []

        # left num (. right num )
        def backtrack(path, left, right):

            if (left == n and right == n):
                result.append(path)
                return

            if (left < n):
                backtrack(path + "(", left + 1, right)

            if (right < left):
                backtrack(path + ")", left, right + 1)


        backtrack("", 0, 0)
        return result