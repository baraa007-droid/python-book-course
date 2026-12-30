# Chapter 19: Binary Search Trees
# A binary search tree with search, insert, delete and traversals.


class TreeNode:
    def __init__(self, e):
        self.element = e
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def clear(self):
        self.root = None
        self.size = 0

    def get_size(self):
        return self.size

    def search(self, e):
        current = self.root
        while current is not None:
            if e < current.element:
                current = current.left
            elif e > current.element:
                current = current.right
            else:
                return True
        return False

    def insert(self, e):
        if self.root is None:
            self.root = TreeNode(e)
            self.size += 1
            return True
        parent = current = self.root
        while current is not None:
            if e < current.element:
                parent, current = current, current.left
            elif e > current.element:
                parent, current = current, current.right
            else:
                return False  # duplicate
        if e < parent.element:
            parent.left = TreeNode(e)
        else:
            parent.right = TreeNode(e)
        self.size += 1
        return True

    def delete(self, e):
        parent = None
        current = self.root
        while current is not None and current.element != e:
            parent = current
            current = current.left if e < current.element else current.right
        if current is None:
            return False
        if current.left is None:
            # Case 1: promote the right child
            if parent is None:
                self.root = current.right
            elif e < parent.element:
                parent.left = current.right
            else:
                parent.right = current.right
        else:
            # Case 2: copy the predecessor (rightmost of left subtree)
            parent_of_rightmost = current
            rightmost = current.left
            while rightmost.right is not None:
                parent_of_rightmost = rightmost
                rightmost = rightmost.right
            current.element = rightmost.element
            if parent_of_rightmost.right is rightmost:
                parent_of_rightmost.right = rightmost.left
            else:
                parent_of_rightmost.left = rightmost.left
        self.size -= 1
        return True

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.element)
        self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node is None:
            return
        result.append(node.element)
        self._preorder(node.left, result)
        self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node is None:
            return
        self._postorder(node.left, result)
        self._postorder(node.right, result)
        result.append(node.element)

    def breadth_first(self):
        result = []
        queue = [self.root] if self.root else []
        while queue:
            node = queue.pop(0)
            result.append(node.element)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

    def path(self, e):
        result = []
        current = self.root
        while current is not None:
            result.append(current.element)
            if e == current.element:
                break
            current = current.left if e < current.element else current.right
        return result

    def height(self, node=None):
        if node is None:
            node = self.root
            if node is None:
                return 0
        left = self.height(node.left) if node.left else 0
        right = self.height(node.right) if node.right else 0
        return 1 + max(left, right)


if __name__ == "__main__":
    tree = BinaryTree()
    for value in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(value)
    print("inorder:", tree.inorder())
    print("preorder:", tree.preorder())
    print("postorder:", tree.postorder())
    print("breadth-first:", tree.breadth_first())
    print("search 60:", tree.search(60), "search 65:", tree.search(65))
    print("path to 60:", tree.path(60), "height:", tree.height())
    tree.delete(50)
    print("after deleting 50:", tree.inorder(), "size:", tree.get_size())
