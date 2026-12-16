# ------------------------------------------------------------
# BST - Check if a binary tree is a valid BST
# ------------------------------------------------------------
# A tree is a BST when, for EVERY node:
#   all values in the left subtree  <= node.data
#   all values in the right subtree >  node.data
# (same rule as insertNode: equal values go to the left)
#
# Common mistake: only comparing a node with its direct children.
# That misses a deep node that breaks the rule with an ancestor.
# Correct idea: pass down the allowed range (low, high) for each node.
#   go left  -> the range becomes (low, node.data]
#   go right -> the range becomes (node.data, high)
# ------------------------------------------------------------
import math


class BSTNode:
    def __init__(self, data):
        self.data = data
        self.leftChild = None
        self.rightChild = None


def isValidBST(rootNode, low=-math.inf, high=math.inf):
    # an empty tree is a valid BST
    if rootNode is None:
        return True
    # the value must be in the range (low, high]
    if rootNode.data <= low or rootNode.data > high:
        return False
    return (isValidBST(rootNode.leftChild, low, rootNode.data) and
            isValidBST(rootNode.rightChild, rootNode.data, high))


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#         70
#        /  \
#      50    90
#     /  \
#   30    60
good = BSTNode(70)
good.leftChild = BSTNode(50)
good.rightChild = BSTNode(90)
good.leftChild.leftChild = BSTNode(30)
good.leftChild.rightChild = BSTNode(60)
print("Valid tree:", isValidBST(good))   # True

#         70
#        /  \
#      50    90
#     /  \
#   30    80   <- 80 > 50 is fine for its parent, but 80 > 70 (the root)
bad = BSTNode(70)
bad.leftChild = BSTNode(50)
bad.rightChild = BSTNode(90)
bad.leftChild.leftChild = BSTNode(30)
bad.leftChild.rightChild = BSTNode(80)
print("Invalid tree:", isValidBST(bad))  # False

print("Empty tree:", isValidBST(None))   # True

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n) - every node is checked once.
# Space: O(h) - the recursion call stack (O(n) worst case, skewed tree).
