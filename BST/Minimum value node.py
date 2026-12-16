# ------------------------------------------------------------
# BST - Minimum value node (and Maximum value node)
# ------------------------------------------------------------
# Minimum = the LEFTMOST node  (keep going left until there is no left child)
# Maximum = the RIGHTMOST node (keep going right until there is no right child)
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


def minValueNode(bstNode):
    current = bstNode
    # keep moving left while a left child exists
    while current.leftChild is not None:
        current = current.leftChild
    return current          # returns the NODE (used later in delete)


def maxValueNode(bstNode):
    current = bstNode
    # keep moving right while a right child exists
    while current.rightChild is not None:
        current = current.rightChild
    return current


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
newBST = BSTNode(None)
for value in [70, 50, 90, 30, 60, 80, 100, 20, 40]:
    insertNode(newBST, value)

print("Minimum value:", minValueNode(newBST).data)   # 20
print("Maximum value:", maxValueNode(newBST).data)   # 100

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(h) - we walk down only the left (or right) edge of the tree.
#        O(log n) if balanced, O(n) in the worst case.
# Space: O(1) - iterative, only the "current" variable is used.
