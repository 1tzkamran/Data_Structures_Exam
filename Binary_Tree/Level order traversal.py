# ------------------------------------------------------------
# Binary Tree - Level order traversal (BFS)
# ------------------------------------------------------------
# Visit the tree level by level, from left to right, using a QUEUE.
#   1) put the root in the queue
#   2) take a node out (popleft), process it
#   3) add its left child, then its right child
#   4) repeat until the queue is empty
# Use deque: popleft() is O(1); list.pop(0) is O(n).
# ------------------------------------------------------------
from collections import deque


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def levelorder(root):
    # Always check for an empty tree first
    if not root:
        return

    queue = deque([root])
    while queue:
        current = queue.popleft()          # take the oldest node
        print(current.data, end=" ")
        if current.left:                   # left child BEFORE right child
            queue.append(current.left)
        if current.right:
            queue.append(current.right)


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

print("Level order:", end=" ")
levelorder(root)          # 10 20 30 40 50 60
print()

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n) - every node is added to the queue and removed once.
# Space: O(n) - in the worst case one level (about n/2 nodes) is in the queue.
