# ------------------------------------------------------------
# BST - Delete a node (3 cases)
# ------------------------------------------------------------
# 1) The node is a LEAF            -> just remove it (return None).
# 2) The node has ONE child         -> replace the node with its child.
# 3) The node has TWO children      -> find the inorder successor
#    (the minimum value in the RIGHT subtree), copy its value into
#    the node, then delete the successor from the right subtree.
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


def inOrderTraversal(rootNode):
    if rootNode is None or rootNode.data is None:
        return
    inOrderTraversal(rootNode.leftChild)
    print(rootNode.data, end=" ")
    inOrderTraversal(rootNode.rightChild)


def minValueNode(bstNode):
    # leftmost node = smallest value
    current = bstNode
    while current.leftChild is not None:
        current = current.leftChild
    return current


def deleteNode(rootNode, nodeValue):
    # Reached an empty spot -> the value is not in the tree
    if rootNode is None:
        return rootNode

    # Use the BST property to find the node first
    if nodeValue < rootNode.data:
        rootNode.leftChild = deleteNode(rootNode.leftChild, nodeValue)
    elif nodeValue > rootNode.data:
        rootNode.rightChild = deleteNode(rootNode.rightChild, nodeValue)

    else:
        # We found the node to delete.

        # Case 1 + Case 2: no left child -> replace with right child
        # (if right child is also None, this is a leaf and we return None)
        if rootNode.leftChild is None:
            return rootNode.rightChild

        # Case 2: no right child -> replace with left child
        if rootNode.rightChild is None:
            return rootNode.leftChild

        # Case 3: two children
        # inorder successor = smallest node in the right subtree
        successor = minValueNode(rootNode.rightChild)
        rootNode.data = successor.data            # copy successor's value
        # remove the successor from the right subtree (it has at most 1 child)
        rootNode.rightChild = deleteNode(rootNode.rightChild, successor.data)

    return rootNode


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#               70
#             /    \
#           50      90
#          /  \    /  \
#        30   60  80  100
#       /  \
#     20   40
newBST = BSTNode(None)
for value in [70, 50, 90, 30, 60, 80, 100, 20, 40]:
    insertNode(newBST, value)

print("Before:", end=" ")
inOrderTraversal(newBST)
print()

newBST = deleteNode(newBST, 20)    # Case 1: leaf
print("Delete 20 (leaf):        ", end=" ")
inOrderTraversal(newBST)
print()

newBST = deleteNode(newBST, 30)    # Case 2: one child (40)
print("Delete 30 (one child):   ", end=" ")
inOrderTraversal(newBST)
print()

newBST = deleteNode(newBST, 70)    # Case 3: two children (root)
print("Delete 70 (two children):", end=" ")
inOrderTraversal(newBST)
print()
print("New root:", newBST.data)    # 80 (the inorder successor of 70)

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(h) - finding the node is one path down, and finding the
#        successor continues down the same subtree. O(log n) if balanced,
#        O(n) in the worst case.
# Space: O(h) - recursive calls use the call stack, one frame per level.
