# ------------------------------------------------------------
# Binary Tree - Search for a value
# ------------------------------------------------------------
# A normal binary tree has NO order between values, so we cannot
# go only left or only right (that is the BST idea). We must check
# every node -> use level order traversal with a queue.
# ------------------------------------------------------------
from collections import deque


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def searchBT(root, value):
    # Special case: empty tree
    if not root:
        return "The tree is empty"

    queue = deque([root])
    while queue:
        current = queue.popleft()
        if current.data == value:          # compare instead of print
            return "Success"
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

    return "Not found"


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#            10
#          /    \
#        20      30
#       /  \    /
#     40   50  60
root = TreeNode(10)
root.left = TreeNode(20)
root.right = TreeNode(30)
root.left.left = TreeNode(40)
root.left.right = TreeNode(50)
root.right.left = TreeNode(60)

print(searchBT(root, 50))    # Success
print(searchBT(root, 70))    # Not found
print(searchBT(None, 10))    # The tree is empty

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n) - in the worst case every node is checked once.
# Space: O(n) - the queue can hold about one full level of the tree.
