# ------------------------------------------------------------
# Binary Tree - Delete a node (using the deepest node)
# ------------------------------------------------------------
# 1) Find the node to delete (the target) with level order.
# 2) Find the DEEPEST node (the last node visited in level order).
# 3) Copy the deepest node's data into the target node.
# 4) Remove the deepest node from the tree.
# This keeps the tree compact (no holes in the middle).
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


def getDeepestNode(root):
    # the last node taken out of the queue is the deepest (rightmost) one
    queue = deque([root])
    current = None
    while queue:
        current = queue.popleft()
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return current


def deleteDeepestNode(root, deepestNode):
    # find the parent of the deepest node and cut the link to it
    queue = deque([root])
    while queue:
        current = queue.popleft()
        if current.right:
            if current.right is deepestNode:
                current.right = None
                return
            queue.append(current.right)
        if current.left:
            if current.left is deepestNode:
                current.left = None
                return
            queue.append(current.left)


def deleteNode(root, value):
    # Special case: empty tree
    if not root:
        print("The tree is empty")
        return None

    # Special case: only one node
    if root.left is None and root.right is None:
        if root.data == value:
            return None            # the tree becomes empty
        print("The value is not found")
        return root

    # 1) find the target node
    target = None
    queue = deque([root])
    while queue:
        current = queue.popleft()
        if current.data == value:
            target = current
            break
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

    if target is None:
        print("The value is not found")
        return root

    # 2) + 3) copy the deepest node's data into the target
    deepestNode = getDeepestNode(root)
    target.data = deepestNode.data

    # 4) remove the deepest node
    deleteDeepestNode(root, deepestNode)
    return root


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#            10                         10
#          /    \                     /    \
#        20      30      ->         60      30
#       /  \    /                  /  \
#     40   50  60                40   50
root = TreeNode(10)
root.left = TreeNode(20)
root.right = TreeNode(30)
root.left.left = TreeNode(40)
root.left.right = TreeNode(50)
root.right.left = TreeNode(60)

root = deleteNode(root, 20)
print("After deleting 20:", end=" ")
levelorder(root)          # 10 60 30 40 50
print()

root = deleteNode(root, 99)   # The value is not found

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n) - finding the target, the deepest node and its parent are
#        each one level order traversal (3 * O(n) = O(n)).
# Space: O(n) - the queue can hold about one full level of the tree.
