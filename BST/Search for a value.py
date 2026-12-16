# ------------------------------------------------------------
# BST - Search for a value
# ------------------------------------------------------------
# Use the BST property: at every node we choose ONE direction.
#   target < current value  -> go left
#   target > current value  -> go right
#   target == current value -> found it
# We use a "current" variable that moves down the tree until it is None.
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


def searchNode(rootNode, nodeValue):
    # Special case: empty tree
    if rootNode is None or rootNode.data is None:
        return "The tree is empty"

    current = rootNode
    while current is not None:
        if nodeValue == current.data:
            return "The value is found"
        elif nodeValue < current.data:
            current = current.leftChild    # smaller -> go left
        else:
            current = current.rightChild   # greater -> go right

    # we fell off the tree -> the value is not there
    return "The value is not found"


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
newBST = BSTNode(None)
for value in [70, 50, 90, 30, 60, 80, 100, 20, 40]:
    insertNode(newBST, value)

print(searchNode(newBST, 60))    # The value is found
print(searchNode(newBST, 65))    # The value is not found
print(searchNode(BSTNode(None), 5))  # The tree is empty

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(h) - we follow only one path from the root (BST property).
#        O(log n) for a balanced tree, O(n) in the worst case.
# Space: O(1) - iterative, we only keep the "current" variable.
