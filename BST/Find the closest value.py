# ------------------------------------------------------------
# BST - Find the closest value to a target
# ------------------------------------------------------------
# Walk down ONE path (BST property) and keep the "best value so far".
# At every node:
#   - if abs(node - target) is smaller than abs(closest - target),
#     this node becomes the new closest value
#   - then go left if target is smaller, right if target is greater
#   - if target == node value, distance is 0 -> we can stop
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


def findClosestValue(rootNode, target):
    # Special case: empty tree
    if rootNode is None or rootNode.data is None:
        return None

    closest = rootNode.data       # best value so far
    current = rootNode

    while current is not None:
        # is this node closer to the target than our best so far?
        if abs(current.data - target) < abs(closest - target):
            closest = current.data

        if target < current.data:
            current = current.leftChild
        elif target > current.data:
            current = current.rightChild
        else:
            # exact match: cannot get closer than distance 0
            break

    return closest


# Variation: FARTHEST value from the target.
# The farthest value is always the minimum or the maximum of the tree,
# so we only need the leftmost and the rightmost nodes.
def findFarthestValue(rootNode, target):
    if rootNode is None or rootNode.data is None:
        return None
    smallest = rootNode
    while smallest.leftChild is not None:
        smallest = smallest.leftChild
    largest = rootNode
    while largest.rightChild is not None:
        largest = largest.rightChild
    if abs(smallest.data - target) >= abs(largest.data - target):
        return smallest.data
    return largest.data


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
newBST = BSTNode(None)
for value in [70, 50, 90, 30, 60, 80, 100, 20, 40]:
    insertNode(newBST, value)

print("Closest to 65:", findClosestValue(newBST, 65))   # 70 (tie 60/70 -> the first one found is kept)
print("Closest to 83:", findClosestValue(newBST, 83))   # 80
print("Closest to 37:", findClosestValue(newBST, 37))   # 40
print("Closest to 90:", findClosestValue(newBST, 90))   # 90
print("Farthest from 83:", findFarthestValue(newBST, 83))  # 20

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(h) - only one path from the root is followed.
#        O(log n) if balanced, O(n) in the worst case.
# Space: O(1) - iterative, only "current" and "closest" are stored.
