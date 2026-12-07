from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:

        if (p is None and q is None):
            return True
        if (p is None or q is None):
            return False

        queue_p = deque()
        queue_q = deque()

        queue_p.append(p)
        queue_q.append(q)

        while (queue_p and queue_q):
            current_p = queue_p.popleft()
            current_q = queue_q.popleft()

            if (current_p is None and current_q is not None):
                return False

            if (current_p is not None and current_q is None):
                return False

            if (current_p is not None and current_q is not None):

                if (current_p.val != current_q.val):
                    return False
                
                queue_p.append(current_p.left)
                queue_p.append(current_p.right)

                queue_q.append(current_q.left)
                queue_q.append(current_q.right)

        if (len(queue_p) != len(queue_q)):
            return False

        return True


from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:

        if (root is None):
            return None

        queue = deque()
        head = root
        queue.append(root)

        while (queue):
            current = queue.popleft()

            left_child = current.left
            right_child = current.right

            current.left = right_child
            current.right = left_child

            if (left_child is not None):
                queue.append(left_child)
            if (right_child is not None):
                queue.append(right_child)
        
        return head
        


from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:

        queue = deque()
        queue.append(root)

        while (queue):
            left_p = 0
            right_p = len(queue) - 1

            while (left_p < right_p):
                left_node = queue[left_p]
                right_node = queue[right_p]

                if (left_node is None and right_node is None):
                    pass

                elif (left_node is None or right_node is None):
                    return False

                elif (left_node.val != right_node.val):
                    return False

                left_p += 1
                right_p -= 1

            for _ in range(len(queue)):
                current = queue.popleft()

                if (current is not None):
                    queue.append(current.left)
                    queue.append(current.right)

        return True


from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        
        if (root is None):
            return False

        queue = deque()
        queue.append((root, root.val))

        while (queue):
            
            current_node, current_sum = queue.popleft()

            if (current_node.left is None and current_node.right is None):
                if (current_sum == targetSum):
                    return True
            
            if (current_node.left is not None):
                queue.append((current_node.left, current_sum + current_node.left.val))

            if (current_node.right is not None):
                queue.append((current_node.right, current_sum + current_node.right.val))

        return False



        