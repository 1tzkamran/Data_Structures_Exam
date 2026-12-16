# ------------------------------------------------------------
# Binary Tree - Height of the tree
# ------------------------------------------------------------
# Height = number of nodes on the LONGEST path from the root to a leaf.
#   height(None) = 0
#   height(node) = 1 + max(height(left), height(right))
# (Some books count EDGES instead: then the answer is this value - 1.)
#
# Two ways:
#   1) recursion (DFS) - the formula above
#   2) level order (BFS) - count how many levels the queue goes through
# ------------------------------------------------------------
from collections import deque


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# 1) Recursive
def heightRecursive(rootNode):
    if rootNode is None:
        return 0
    leftHeight = heightRecursive(rootNode.left)
    rightHeight = heightRecursive(rootNode.right)
    return 1 + max(leftHeight, rightHeight)


# 2) Level order: process the queue ONE LEVEL at a time
def heightLevelOrder(rootNode):
    if rootNode is None:
        return 0
    queue = deque([rootNode])
    height = 0
    while queue:
        height += 1                        # we are on a new level
        for _ in range(len(queue)):        # all nodes of this level
            node = queue.popleft()
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return height


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#             N1
#            /  \
#          N2    N3
#         /  \
#       N4    N5
#               \
#                N6
root = TreeNode("N1")
root.left = TreeNode("N2")
root.right = TreeNode("N3")
root.left.left = TreeNode("N4")
root.left.right = TreeNode("N5")
root.left.right.right = TreeNode("N6")

print("Recursive height:  ", heightRecursive(root))      # 4
print("Level order height:", heightLevelOrder(root))     # 4
print("Single node:", heightRecursive(TreeNode("A")))    # 1
print("Empty tree: ", heightLevelOrder(None))            # 0

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Recursive:   Time O(n) - every node visited once.
#              Space O(h) - the call stack (O(n) worst case, skewed tree).
# Level order: Time O(n) - every node enters the queue once.
#              Space O(w) - w = max number of nodes on one level (O(n) worst case).
