class BTreeNode:
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []

class BTree:
    def __init__(self, t):
        self.root = BTreeNode(True)
        self.t = t 

    def insert(self, key, data):
        if len(self.root.keys) == (2 * self.t) - 1:
            new_node = BTreeNode()
            new_node.children.append(self.root)
            self.split_child(new_node, 0)
            self.root = new_node
        self._insert_non_full(self.root, key, data)

    def _insert_non_full(self, node, key, data):
        i = len(node.keys) - 1
        if node.leaf:
            node.keys.append((key, data))
            node.keys.sort()
        else:
            while i >= 0 and key < node.keys[i][0]:
                i -= 1
            i += 1
            if len(node.children[i].keys) == (2 * self.t) - 1:
                self.split_child(node, i)
                if key > node.keys[i][0]:
                    i += 1
            self._insert_non_full(node.children[i], key, data)

    def split_child(self, parent, i):
        t = self.t
        node = parent.children[i]
        new_node = BTreeNode(node.leaf)
        parent.keys.insert(i, node.keys[t - 1])
        parent.children.insert(i + 1, new_node)
        new_node.keys = node.keys[t:(2 * t) - 1]
        node.keys = node.keys[0:t - 1]
        if not node.leaf:
            new_node.children = node.children[t:(2 * t)]
            node.children = node.children[0:t]

    def search(self, node, key):
        i = 0
        while i < len(node.keys) and key > node.keys[i][0]:
            i += 1
        if i < len(node.keys) and key == node.keys[i][0]:
            return node.keys[i][1]
        elif node.leaf:
            return None
        else:
            return self.search(node.children[i], key)
