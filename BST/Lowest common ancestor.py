# ------------------------------------------------------------
# BST - Lowest Common Ancestor (LCA)
# ------------------------------------------------------------
# The LCA of two values a and b is the DEEPEST node that has both of
# them in its subtree (a node counts as its own ancestor).
#
# In a BST we use the order of the values, starting at the root:
#   both values smaller than the node -> LCA is in the LEFT subtree
#   both values bigger than the node  -> LCA is in the RIGHT subtree
#   otherwise (they split here, or one of them IS the node) -> this node
# ------------------------------------------------------------


class BSTNode:
    def __init__(self, data):
        self.data = data
        self.leftChild = None
        self.rightChild = None


def insertNode(rootNode, nodeValue):
    if rootNode.data is None:
        rootNode.data = nodeValue
    elif nodeValue <= rootNode.data:
        if rootNode.leftChild is None:
            rootNode.leftChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.leftChild, nodeValue)
    else:
        if rootNode.rightChild is None:
            rootNode.rightChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.rightChild, nodeValue)
    return "The node has been successfully inserted"


def lowestCommonAncestor(rootNode, a, b):
    # assumes both a and b are in the tree
    current = rootNode
    while current is not None:
        if a < current.data and b < current.data:
            current = current.leftChild       # both on the left
        elif a > current.data and b > current.data:
            current = current.rightChild      # both on the right
        else:
            return current.data               # the paths split here
    return None                               # empty tree


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
newBST = BSTNode(None)
for value in [70, 50, 90, 30, 60, 80, 100, 20, 40]:
    insertNode(newBST, value)
#               70
#            /      \
#          50        90
#         /  \      /  \
#       30    60  80    100
#      /  \
#    20    40

print("LCA(20, 40): ", lowestCommonAncestor(newBST, 20, 40))   # 30
print("LCA(20, 60): ", lowestCommonAncestor(newBST, 20, 60))   # 50
print("LCA(40, 100):", lowestCommonAncestor(newBST, 40, 100))  # 70
print("LCA(50, 40): ", lowestCommonAncestor(newBST, 50, 40))   # 50 (50 is an ancestor of 40)

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(h) - we walk down one path from the root.
#        O(log n) for a balanced tree, O(n) for a skewed tree.
# Space: O(1) - iterative, only the "current" pointer.
