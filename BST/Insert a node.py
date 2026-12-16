# ------------------------------------------------------------
# BST - Insert a node
# ------------------------------------------------------------
# BST property: every value in the LEFT subtree is smaller (or equal),
# every value in the RIGHT subtree is greater.
# To insert, we walk down ONE path: go left if the new value is
# smaller or equal, go right if it is greater, until we find an
# empty spot (None) and put the new node there.
# ------------------------------------------------------------


class BSTNode:
    def __init__(self, data):
        self.data = data          # the value stored in this node
        self.leftChild = None     # smaller (or equal) values go here
        self.rightChild = None    # greater values go here


def insertNode(rootNode, nodeValue):
    # Case 1: the tree is empty (root was created as BSTNode(None))
    if rootNode.data is None:
        rootNode.data = nodeValue

    # Case 2: the new value belongs in the LEFT subtree
    elif nodeValue <= rootNode.data:
        if rootNode.leftChild is None:
            # empty spot found -> create the new node here
            rootNode.leftChild = BSTNode(nodeValue)
        else:
            # keep going down the left side
            insertNode(rootNode.leftChild, nodeValue)

    # Case 3: the new value belongs in the RIGHT subtree
    else:
        if rootNode.rightChild is None:
            rootNode.rightChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.rightChild, nodeValue)

    return "The node has been successfully inserted"


# Inorder traversal (left -> root -> right) prints a BST in sorted order.
# We use it here only to check that the insertions are correct.
def inOrderTraversal(rootNode):
    if rootNode is None or rootNode.data is None:
        return
    inOrderTraversal(rootNode.leftChild)
    print(rootNode.data, end=" ")
    inOrderTraversal(rootNode.rightChild)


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
print(insertNode(newBST, 70))
insertNode(newBST, 50)
insertNode(newBST, 90)
insertNode(newBST, 30)
insertNode(newBST, 60)
insertNode(newBST, 80)
insertNode(newBST, 100)
insertNode(newBST, 20)
insertNode(newBST, 40)

print("Inorder:", end=" ")
inOrderTraversal(newBST)   # 20 30 40 50 60 70 80 90 100
print()

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(h) - we follow only one path from the root down to a leaf.
#        h = O(log n) if the tree is balanced, O(n) in the worst case
#        (e.g. values inserted in sorted order -> tree looks like a linked list).
# Space: O(h) - the function is recursive, so the call stack grows
#        by one frame for every level we go down.
