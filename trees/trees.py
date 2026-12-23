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
            self.insert_node(self.root, value)

    def insert_node(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self.insert_node(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self.insert_node(node.right, value)

    def inorder(self, node):
        # if not node:
        #     return []

        # return self.inorder(node.left) + [node.value] + self.inorder(node.right)
        if not node:
            return []

        stack = []
        curr = node
        res = []

        while stack or curr:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            res.append(curr.value)
            curr = curr.right
        return res


    def preorder(self, node):
        # if not node:
        #     return []

        # return [node.value] + self.preorder(node.left) + self.preorder(node.right)

        if not node:
            return []

        stack, res = [node], []

        while stack:
            curr = stack.pop()
            res.append(curr.value)
            if curr.right:
                stack.append(curr.right)
            if curr.left:
                stack.append(curr.left)
        return res

    def postorder(self, node):
        # if not node:
        #     return []

        # return self.postorder(node.left) + self.postorder(node.right) + [node.value]

        if not node:
            return []

        stack, res = [node], []

        while stack:
            curr = stack.pop()
            res.append(curr.value)
            if curr.left:
                stack.append(curr.left)
            if curr.right:
                stack.append(curr.right)
        return res[::-1]

    # In simple terms, BFS (Breadth-First Search)
    def level_order(self, node):
        if not node:
            return []

        queue, res = [node], []
        while queue:
            curr = queue.pop(0)
            res.append(curr.value)
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)
        return res

    def max_depth(self, node):
        if not node:
            return 0

        left = self.max_depth(node.left)
        right = self.max_depth(node.right)
        return max(left, right) + 1


    def bfs(self, node):
        if not node:
            return [] 

        queue = [node]
        res = []
        # depth = 0

        while queue:
            length = len(queue)
            level = []

            for _ in range(length):
                curr = queue.pop(0)
                level.append(curr.value)

                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)

            res.append(level)
            # depth += 1
        return res
    
        
if __name__ == "__main__":
    tree = BinaryTree()
    values = [-10,-3,0,5,9]
    for value in values:
        tree.insert(value)

    print("Inorder Traversal:", tree.inorder(tree.root))
    print("Preorder Traversal:", tree.preorder(tree.root))
    print("Postorder Traversal:", tree.postorder(tree.root))
    # print(f"Level order traversal: {tree.level_order(tree.root)}")
    # print(f"Max depth of the tree: {tree.max_depth(tree.root)}")
    # print(f"BFS traversal depth: {tree.bfs(tree.root)}")



def max_depth(node):
    if not node:
        return 0

    left = max_depth(node.left)
    right = max_depth(node.right)

    return 1 + max(left, right)
