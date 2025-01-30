# Define B-Tree Node class
class BTreeNode:

    # Define constructor
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []         # List of keys
        self.pointers = []     # Corresponding pointers (indices or record IDs)
        self.children = []     # List of child nodes

    # Find the index of the first key greater than or equal to k
    def find_key(self, k):
        idx = 0
        while idx < len(self.keys) and self.keys[idx] < k:
            idx += 1
        return idx

    # Delete function
    def delete(self, k, t):
        idx = self.find_key(k)
        if idx < len(self.keys) and self.keys[idx] == k:
            if self.leaf:
                self.remove_from_leaf(idx)
            else:
                self.remove_from_non_leaf(idx, t)
        else:
            if self.leaf:
                print(f"Key {k} not found in the tree.")
                return
            flag = (idx == len(self.keys))
            if len(self.children[idx].keys) < t:
                self.fill(idx, t)
            if flag and idx > len(self.keys):
                self.children[idx - 1].delete(k, t)
            else:
                self.children[idx].delete(k, t)

    # Remove key from leaf node
    def remove_from_leaf(self, idx):
        self.keys.pop(idx)
        self.pointers.pop(idx)

    # Remove key from non-leaf node
    def remove_from_non_leaf(self, idx, t):
        k = self.keys[idx]
        if len(self.children[idx].keys) >= t:
            pred_key, pred_pointer = self.get_pred(idx)
            self.keys[idx] = pred_key
            self.pointers[idx] = pred_pointer
            self.children[idx].delete(pred_key, t)
        elif len(self.children[idx + 1].keys) >= t:
            succ_key, succ_pointer = self.get_succ(idx)
            self.keys[idx] = succ_key
            self.pointers[idx] = succ_pointer
            self.children[idx + 1].delete(succ_key, t)
        else:
            self.merge(idx)
            self.children[idx].delete(k, t)

    # Get predecessor key
    def get_pred(self, idx):
        current = self.children[idx]
        while not current.leaf:
            current = current.children[-1]
        return current.keys[-1], current.pointers[-1]

    # Get successor key
    def get_succ(self, idx):
        current = self.children[idx + 1]
        while not current.leaf:
            current = current.children[0]
        return current.keys[0], current.pointers[0]

    # Fill child node if it has less than t-1 keys
    def fill(self, idx, t):
        if idx != 0 and len(self.children[idx - 1].keys) >= t:
            self.borrow_from_prev(idx)
        elif idx != len(self.keys) and len(self.children[idx + 1].keys) >= t:
            self.borrow_from_next(idx)
        else:
            if idx != len(self.keys):
                self.merge(idx)
            else:
                self.merge(idx - 1)

    # Borrow from previous sibling
    def borrow_from_prev(self, idx):
        child = self.children[idx]
        sibling = self.children[idx - 1]

        child.keys.insert(0, self.keys[idx - 1])
        child.pointers.insert(0, self.pointers[idx - 1])

        if not child.leaf:
            child.children.insert(0, sibling.children.pop())

        self.keys[idx - 1] = sibling.keys.pop()
        self.pointers[idx - 1] = sibling.pointers.pop()

    # Borrow from next sibling
    def borrow_from_next(self, idx):
        child = self.children[idx]
        sibling = self.children[idx + 1]

        child.keys.append(self.keys[idx])
        child.pointers.append(self.pointers[idx])

        if not child.leaf:
            child.children.append(sibling.children.pop(0))

        self.keys[idx] = sibling.keys.pop(0)
        self.pointers[idx] = sibling.pointers.pop(0)

    # Merge child with sibling
    def merge(self, idx):
        child = self.children[idx]
        sibling = self.children[idx + 1]

        child.keys.append(self.keys.pop(idx))
        child.pointers.append(self.pointers.pop(idx))

        child.keys.extend(sibling.keys)
        child.pointers.extend(sibling.pointers)

        if not child.leaf:
            child.children.extend(sibling.children)

        self.children.pop(idx + 1)


# Define B-Tree class
class BTree:

    # Define constructor
    def __init__(self, t):
        self.root = BTreeNode(leaf=True)
        self.t = t  # Number of minimum degree

    # Define search function
    def search(self, k, node=None):
        node = self.root if node is None else node
        idx = node.find_key(k)
        if idx < len(node.keys) and node.keys[idx] == k:
            return node.pointers[idx]
        elif node.leaf:
            return None
        else:
            return self.search(k, node.children[idx])

    # Define insert function
    def insert(self, k, pointer):
        root = self.root
        if len(root.keys) == (2 * self.t) - 1:
            temp = BTreeNode()
            self.root = temp
            temp.leaf = False
            temp.children.append(root)
            self.split_child(temp, 0)
            self.insert_non_full(temp, k, pointer)
        else:
            self.insert_non_full(root, k, pointer)

    # Define insert_non_full function
    def insert_non_full(self, node, k, pointer):
        i = len(node.keys) - 1
        if node.leaf:
            # Find the position to insert
            while i >= 0 and node.keys[i] > k:
                i -= 1
            node.keys.insert(i + 1, k)
            node.pointers.insert(i + 1, pointer)
        else:
            while i >= 0 and node.keys[i] > k:
                i -= 1
            i += 1
            if len(node.children[i].keys) == (2 * self.t) - 1:
                self.split_child(node, i)
                if node.keys[i] < k:
                    i += 1
            self.insert_non_full(node.children[i], k, pointer)

    # Define split_child function
    def split_child(self, parent, i):
        t = self.t
        y = parent.children[i]
        z = BTreeNode(leaf=y.leaf)
        z.keys = y.keys[t:]
        z.pointers = y.pointers[t:]

        if not y.leaf:
            z.children = y.children[t:]
            y.children = y.children[:t]

        y.keys = y.keys[:t - 1]
        y.pointers = y.pointers[:t - 1]

        parent.children.insert(i + 1, z)
        parent.keys.insert(i, y.keys.pop())
        parent.pointers.insert(i, y.pointers.pop())
        
    # Define delete function
    def delete(self, k):
        if not self.root:
            print("The tree is empty")
            return

        self.root.delete(k, self.t)

        # If the root node has no keys, update the root
        if len(self.root.keys) == 0:
            if self.root.leaf:
                self.root = None
            else:
                self.root = self.root.children[0]
