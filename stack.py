class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """

        result = []
        star = 0

        for i in range(len(s) - 1, -1, -1):
            if (s[i] == "*"):
                star += 1
            else:
                if (star == 0):
                    result += s[i]
                else:
                    star -= 1

        return "".join(reversed(result))


from collections import deque

class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """

        def is_collision(old, new):
            if (new * old > 0):
                return False
            if (old < 0 and new > 0):
                return False
            if (old > 0 and new < 0):
                return True

        result = []

        for i in range(len(asteroids)):
            current = asteroids[i]

            if (len(result) == 0):
                result.append(current)
                continue

            result.append(current)

            new = result[len(result) - 1]
            old = result[len(result) - 2]
            while (is_collision(old, new)):
                if (abs(new) > abs(old)):
                    result.pop()
                    result.pop()
                    result.append(new)
                elif (abs(new) < abs(old)):
                    result.pop()
                    break
                else:
                    result.pop()
                    result.pop()
                    break
                new = result[len(result) - 1]
                old = result[len(result) - 2]

        return result




class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """

        num = 0
        current = ""
        stack = []

        for val in s:
            if (val.isdigit()):
                num = num * 10 + int(val)
            elif (val == "["):
                stack.append([current, num])
                num = 0
                current = ""
            elif (val == "]"):
                old_val, old_num = stack.pop()
                current = old_val + (old_num * current)
            else:
                current = current + val

        return current

        
class Solution:
    def isValid(self, s: str) -> bool:

        def check_bracket(x, y):
            if (x == "("):
                if (y == ")"):
                    return True
                else:
                    return False

            if (x == "["):
                if (y == "]"):
                    return True
                else:
                    return False

            if (x == "{"):
                if (y == "}"):
                    return True
                else:
                    return False

        list_s = list(s)

        stack = []

        while (list_s):

            list_s_pop = list_s.pop()

            if (stack):
                top_element = stack[-1]

                if (check_bracket(list_s_pop, top_element)):
                    stack.pop()
                    continue

            stack.append(list_s_pop)

        return not stack


class Solution:
    def simplifyPath(self, path: str) -> str:

        array = path.split("/")
        while "" in array:
            array.remove("")

        result = []
        skip = 0

        while array:
            current = array.pop()

            if (current == "."):
                continue

            elif (current == ".."):
                skip += 1

            elif (skip > 0):
                skip -= 1

            else:
                result.append(current)
                result.append("/")

        if (not result):
            return "/"

        return "".join(reversed(result))



import heapq

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []
        

    def push(self, value: int) -> None:
        self.stack.append(value)
    
        if (not self.min_stack or value <= self.min_stack[-1]):
            self.min_stack.append(value)

        

    def pop(self) -> None:
        removed = self.stack.pop()
        
        if (removed == self.min_stack[-1]):
            self.min_stack.pop()


    def top(self) -> int:
        return self.stack[-1]

        

    def getMin(self) -> int:
        return self.min_stack[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()



class Solution:
    def evalRPN(self, tokens: list[str]) -> int:

        expression = ['+', '-', '*', '/']
        stack = []

        for i in range(len(tokens)):

            current = tokens[i]

            if (current not in expression):
                stack.append(int(current))

            else:
                second = stack.pop()
                first = stack.pop()

                if (current == '+'):
                    stack.append(first + second)
                elif (current == '-'):
                    stack.append(first - second)
                elif (current == '*'):
                    stack.append(first * second)
                elif (current == '/'):
                    stack.append(int(first / second))

        return stack.pop()