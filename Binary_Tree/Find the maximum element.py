# ------------------------------------------------------------
# Binary Tree - Find the maximum element
# ------------------------------------------------------------
# No order between values -> every node must be checked.
# Level order traversal, but instead of printing we keep the
# "best value so far" (the maximum).
# Variations (Day 3 of the revision plan): minimum, count, sum.
# ------------------------------------------------------------
from collections import deque


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def findMax(root):
    # Special case: empty tree
    if not root:
        return None

    maximum = root.data            # start with the root's value
    queue = deque([root])
    while queue:
        current = queue.popleft()
        if current.data > maximum:
            maximum = current.data
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return maximum


def findMin(root):
    # same pattern, compare with "<" instead of ">"
    if not root:
        return None
    minimum = root.data
    queue = deque([root])
    while queue:
        current = queue.popleft()
        if current.data < minimum:
            minimum = current.data
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return minimum


def countNodes(root):
    # same pattern, add 1 for every node
    if not root:
        return 0
    count = 0
    queue = deque([root])
    while queue:
        current = queue.popleft()
        count += 1
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return count


def sumNodes(root):
    # same pattern, add the value of every node
    if not root:
        return 0
    total = 0
    queue = deque([root])
    while queue:
        current = queue.popleft()
        total += current.data
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return total


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#            15
#          /    \
#        42      7
#       /  \    /
#      3   28  91
root = TreeNode(15)
root.left = TreeNode(42)
root.right = TreeNode(7)
root.left.left = TreeNode(3)
root.left.right = TreeNode(28)
root.right.left = TreeNode(91)

print("Maximum element:", findMax(root))    # 91
print("Minimum element:", findMin(root))    # 3
print("Number of nodes:", countNodes(root)) # 6
print("Sum of nodes:", sumNodes(root))      # 186
print("Maximum of empty tree:", findMax(None))  # None

# ------------------------------------------------------------
# Complexity (same for max, min, count and sum)
# ------------------------------------------------------------
# Time:  O(n) - every node is added to the queue and removed once.
# Space: O(n) - the queue can hold about one full level (n/2 nodes).
