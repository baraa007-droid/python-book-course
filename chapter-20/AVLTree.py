"""AVL tree: a self-balancing binary search tree (Chapter 20).

Balance factor convention (as in the book):
    balance factor = height(right subtree) - height(left subtree)
A leaf has height 0; an empty subtree has height -1.
Every node's balance factor stays in {-1, 0, 1}.
"""


class AVLTreeNode:
    """A tree node that also stores the height of its subtree."""

    def __init__(self, element):
        self.element = element
        self.left = None
        self.right = None
        self.height = 0


class AVLTree:
    def __init__(self):
        self.root = None
        self.size = 0

    # ---------- helpers ----------
    def height(self, node):
        return -1 if node is None else node.height

    def balance_factor(self, node):
        if node is None:
            return 0
        return self.height(node.right) - self.height(node.left)

    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def create_new_node(self, element):
        return AVLTreeNode(element)

    # ---------- rotations ----------
    def balance_ll(self, a):
        """LL imbalance at a: single right rotation."""
        b = a.left
        a.left = b.right
        b.right = a
        self.update_height(a)
        self.update_height(b)
        return b

    def balance_rr(self, a):
        """RR imbalance at a: single left rotation."""
        b = a.right
        a.right = b.left
        b.left = a
        self.update_height(a)
        self.update_height(b)
        return b

    def balance_lr(self, a):
        """LR imbalance at a: left rotation at b, then right at a."""
        b = a.left
        c = b.right
        a.left = c.right
        c.right = a
        b.right = c.left
        c.left = b
        self.update_height(a)
        self.update_height(b)
        self.update_height(c)
        return c

    def balance_rl(self, a):
        """RL imbalance at a: right rotation at b, then left at a."""
        b = a.right
        c = b.left
        a.right = c.left
        c.left = a
        b.left = c.right
        c.right = b
        self.update_height(a)
        self.update_height(b)
        self.update_height(c)
        return c

    def rebalance(self, node):
        self.update_height(node)
        bf = self.balance_factor(node)
        if bf == -2:  # left-heavy
            if self.balance_factor(node.left) <= 0:
                return self.balance_ll(node)
            return self.balance_lr(node)
        if bf == 2:  # right-heavy
            if self.balance_factor(node.right) >= 0:
                return self.balance_rr(node)
            return self.balance_rl(node)
        return node

    # ---------- insert ----------
    def insert(self, element):
        """Insert element; return True if added, False if duplicate."""
        before = self.size
        self.root = self._insert(self.root, element)
        return self.size > before

    def _insert(self, node, element):
        if node is None:
            self.size += 1
            return self.create_new_node(element)
        if element < node.element:
            node.left = self._insert(node.left, element)
        elif element > node.element:
            node.right = self._insert(node.right, element)
        else:
            return node  # duplicate: no change
        return self.rebalance(node)

    # ---------- delete ----------
    def delete(self, element):
        """Delete element; return True if removed, False if absent."""
        before = self.size
        self.root = self._delete(self.root, element)
        return self.size < before

    def _delete(self, node, element):
        if node is None:
            return None
        if element < node.element:
            node.left = self._delete(node.left, element)
        elif element > node.element:
            node.right = self._delete(node.right, element)
        else:
            self.size -= 1
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # two children: copy the inorder successor, delete it below
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.element = successor.element
            self.size += 1  # the recursive delete below decrements again
            node.right = self._delete(node.right, successor.element)
        return self.rebalance(node)

    # ---------- search and traversals ----------
    def search(self, element):
        node = self.root
        while node is not None:
            if element < node.element:
                node = node.left
            elif element > node.element:
                node = node.right
            else:
                return True
        return False

    def inorder(self):
        result = []

        def walk(node):
            if node is not None:
                walk(node.left)
                result.append(node.element)
                walk(node.right)

        walk(self.root)
        return result

    def preorder(self):
        result = []

        def walk(node):
            if node is not None:
                result.append(node.element)
                walk(node.left)
                walk(node.right)

        walk(self.root)
        return result

    def is_balanced(self):
        """True if every balance factor is in {-1, 0, 1} and heights agree."""

        def check(node):
            if node is None:
                return -1, True
            lh, lok = check(node.left)
            rh, rok = check(node.right)
            h = 1 + max(lh, rh)
            ok = lok and rok and abs(rh - lh) <= 1 and node.height == h
            return h, ok

        return check(self.root)[1]
