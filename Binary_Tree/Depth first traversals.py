# ------------------------------------------------------------
# Binary Tree - Preorder, Inorder and Postorder traversal (DFS)
# ------------------------------------------------------------
# All three go DEEP first (recursion). They differ only in WHEN we
# visit the root compared to its children:
#   Preorder:  root -> left -> right
#   Inorder:   left -> root -> right
#   Postorder: left -> right -> root
# Base case for all three: the node is None -> stop.
# ------------------------------------------------------------


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def preOrderTraversal(rootNode, result):
    if rootNode is None:
        return result
    result.append(rootNode.data)              # root
    preOrderTraversal(rootNode.left, result)  # left
    preOrderTraversal(rootNode.right, result) # right
    return result


def inOrderTraversal(rootNode, result):
    if rootNode is None:
        return result
    inOrderTraversal(rootNode.left, result)   # left
    result.append(rootNode.data)              # root
    inOrderTraversal(rootNode.right, result)  # right
    return result


def postOrderTraversal(rootNode, result):
    if rootNode is None:
        return result
    postOrderTraversal(rootNode.left, result)  # left
    postOrderTraversal(rootNode.right, result) # right
    result.append(rootNode.data)               # root
    return result


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
#             Drinks
#            /      \
#         Hot        Cold
#        /   \       /
#     Tea  Coffee  Cola
root = TreeNode("Drinks")
root.left = TreeNode("Hot")
root.right = TreeNode("Cold")
root.left.left = TreeNode("Tea")
root.left.right = TreeNode("Coffee")
root.right.left = TreeNode("Cola")

print("Preorder: ", preOrderTraversal(root, []))
# ['Drinks', 'Hot', 'Tea', 'Coffee', 'Cold', 'Cola']
print("Inorder:  ", inOrderTraversal(root, []))
# ['Tea', 'Hot', 'Coffee', 'Drinks', 'Cola', 'Cold']
print("Postorder:", postOrderTraversal(root, []))
# ['Tea', 'Coffee', 'Hot', 'Cola', 'Cold', 'Drinks']
print("Empty tree:", preOrderTraversal(None, []))   # []

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n) - every node is visited exactly once.
# Space: O(n) - the result list; the recursion stack is O(h), which is
#        O(n) in the worst case (a skewed tree) and O(log n) when balanced.
