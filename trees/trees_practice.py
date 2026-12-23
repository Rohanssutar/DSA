class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class BinaryTree:
    def __init__(self, root=None):
        self.root = root

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self.insert_recursive(self.root, value)

    def insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self.insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self.insert_recursive(node.right, value)

    def inorder(self, node):
        if not node:
            return []

        return self.inorder(node.left) + [node.value] + self.inorder(node.right)

    # Max Depth of a binary tree
    def maxDepth(self, node):
        if not node:
            return 0

        leftHeight = self.maxDepth(node.left)
        rightHeight = self.maxDepth(node.right)

        return 1 + max(leftHeight, rightHeight)

    # Invert Tree
    def invertTree(self, node):
        if not node:
            return None

        node.left, node.right = self.invertTree(node.right), self.invertTree(node.left)
        return node

    # Same Tree
    def sameTree(self, node1, node2):
        if not node1 and not node2:
            return True
        if not node1 or not node2:
            return False
        if node1.value != node2.value:
            return False

        return (
            self.sameTree(node1.left, node2.left) and 
            self.sameTree(node1.right, node2.right)
        )

    # SubTree of Another Tree
    def subTree(self, root, subRoot):
        def sameTree(root, subRoot):
            if not root and not subRoot:
                return True
            if not root or not subRoot:
                return False
            if root.value != subRoot.value:
                return False

            return(
                sameTree(root.left, subRoot.left) and
                sameTree(root.right, subRoot.right)
            )
        # Check if tree is empty
        if not subRoot:
            return True
        if not root:
            return False

        return(
            sameTree(root, subRoot) or
            self.subTree(root.left, subRoot) or 
            self.subTree(root.right, subRoot)
        )

    def LCA(self, root, p, q):
        lca = [root]

        def search(root):
            if not root:
                return

            lca[0] = root
            if root is p or root is q:
                return
            elif root.value < p.value and root.value < q.value:
                search(root.right)
            elif root.value > p.value and root.value > q.value:
                search(root.left)
            else:
                return
        search(root)
        return lca[0]


if __name__ == "__main__":
    tree = BinaryTree()
    values = [1,4,2,3,5]
    tree1 = BinaryTree()
    tree2 = BinaryTree()
    p, q = 2, 8
    root1 = [4,1,2]
    root2 = [1,2,3]
    subRoot = [1,4,2]

    for value in root1:
        tree1.insert(value)
    for value in root2:
        tree2.insert(value)

    for value in values:
        tree.insert(value)

    # print(f"Max depth of the tree: {tree.maxDepth(tree.root)}")
    # print(f"Inverted tree: {tree.inorder(tree.invertTree(tree.root))}")
    # print(f"Are both the trees same? {tree.sameTree(tree1.root, tree2.root)}")
    print(f"SubTree of another tree: {tree.subTree(tree.root, tree1.root)}")