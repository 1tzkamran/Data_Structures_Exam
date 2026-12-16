# ------------------------------------------------------------
# Binary Tree - Insert a node
# ------------------------------------------------------------
# In a normal binary tree there is no order between values.
# The new node goes to the FIRST EMPTY position found by level order
# (checking the left child before the right child).
# ------------------------------------------------------------
from collections import deque


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def levelorder(root):
    if not root:
        return
    queue = deque([root])
    while queue:
        current = queue.popleft()
        print(current.data, end=" ")
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)


def insertNode(root, newNode):
    # Empty tree -> the new node becomes the root
    if not root:
        return newNode

    queue = deque([root])
    while queue:
        current = queue.popleft()

        # first empty LEFT spot -> insert here
        if current.left is None:
            current.left = newNode
            return root
        queue.append(current.left)

        # first empty RIGHT spot -> insert here
        if current.right is None:
            current.right = newNode
            return root
        queue.append(current.right)

    return root


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#            10                         10
#          /    \                     /    \
#        20      30      ->         20      30
#       /  \    /                  /  \    /  \
#     40   50  60                40   50  60   70
root = TreeNode(10)
root.left = TreeNode(20)
root.right = TreeNode(30)
root.left.left = TreeNode(40)
root.left.right = TreeNode(50)
root.right.left = TreeNode(60)

root = insertNode(root, TreeNode(70))
print("After inserting 70:", end=" ")
levelorder(root)          # 10 20 30 40 50 60 70
print()

# Empty tree case
emptyRoot = insertNode(None, TreeNode(5))
print("Insert into empty tree:", end=" ")
levelorder(emptyRoot)     # 5
print()

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n) - in the worst case we visit every node before finding a spot.
# Space: O(n) - the queue can hold about one full level (n/2 nodes).
