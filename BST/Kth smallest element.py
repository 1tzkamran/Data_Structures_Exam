# ------------------------------------------------------------
# BST - K-th smallest element
# ------------------------------------------------------------
# Inorder traversal (left -> root -> right) visits a BST in SORTED order.
# So the k-th node we visit in inorder is the k-th smallest value.
# We count nodes as we visit them and stop when the count reaches k.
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


def kthSmallest(rootNode, k):
    # Special case: empty tree
    if rootNode is None or rootNode.data is None:
        return None

    # Iterative inorder traversal using a stack
    stack = []
    current = rootNode
    count = 0

    while stack or current is not None:
        # 1) go as far LEFT as possible, saving nodes on the stack
        while current is not None:
            stack.append(current)
            current = current.leftChild

        # 2) visit the node (this is the next smallest value)
        current = stack.pop()
        count += 1
        if count == k:
            return current.data

        # 3) then move to the right subtree
        current = current.rightChild

    # k is bigger than the number of nodes
    return None


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
newBST = BSTNode(None)
for value in [70, 50, 90, 30, 60, 80, 100, 20, 40]:
    insertNode(newBST, value)
# sorted: 20 30 40 50 60 70 80 90 100

print("1st smallest:", kthSmallest(newBST, 1))   # 20
print("3rd smallest:", kthSmallest(newBST, 3))   # 40
print("6th smallest:", kthSmallest(newBST, 6))   # 70
print("10th smallest:", kthSmallest(newBST, 10)) # None (only 9 nodes)

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(h + k) - we go down to the leftmost node (h steps) and then
#        visit k nodes. Worst case O(n) when k = n or the tree is skewed.
# Space: O(h) - the stack holds at most one path from root to leaf.
