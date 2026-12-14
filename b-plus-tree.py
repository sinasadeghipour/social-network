# Define B+ Tree Node class
class BPTreeNode:

    def __init__(self, t, leaf=False):
        self.t = t                    # Minimum degree
        self.leaf = leaf              # True if node is leaf
        self.keys = []                # List of keys
        self.children = []            # List of child nodes
        self.next = None              # Pointer to next leaf node (for leaves)

    # Find the index of the first key greater than or equal to k
    def find_key(self, k):
        idx = 0
        while idx < len(self.keys) and self.keys[idx] < k:
            idx += 1
        return idx

# Define B+ Tree class
class BPTree:

    def __init__(self, t):
        self.root = BPTreeNode(t, leaf=True)
        self.t = t  # Minimum degree

    # Search function
    def search(self, k, node=None):
        node = self.root if node is None else node
        idx = node.find_key(k)

        if node.leaf:
            if idx < len(node.keys) and node.keys[idx] == k:
                return node.children[idx]  # Return the record ID or data pointer
            else:
                return None
        else:
            return self.search(k, node.children[idx])

    # Insert function
    def insert(self, k, pointer):
        root = self.root
        if len(root.keys) == (2 * self.t) - 1:
            new_root = BPTreeNode(self.t)
            new_root.children.append(self.root)
            new_root.leaf = False
            self.root = new_root
            self.split_child(new_root, 0)
            self.insert_non_full(new_root, k, pointer)
        else:
            self.insert_non_full(root, k, pointer)

    # Insert into a non-full node
    def insert_non_full(self, node, k, pointer):
        idx = node.find_key(k)

        if node.leaf:
            node.keys.insert(idx, k)
            node.children.insert(idx, pointer)
        else:
            if len(node.children[idx].keys) == (2 * self.t) - 1:
                self.split_child(node, idx)
                if k > node.keys[idx]:
                    idx += 1
            self.insert_non_full(node.children[idx], k, pointer)

    # Split the child node
    def split_child(self, parent, idx):
        t = self.t
        node_to_split = parent.children[idx]
        new_node = BPTreeNode(t, leaf=node_to_split.leaf)

        mid_key_index = t - 1

        # For leaf nodes
        if node_to_split.leaf:
            new_node.keys = node_to_split.keys[t - 1:]
            new_node.children = node_to_split.children[t - 1:]

            node_to_split.keys = node_to_split.keys[:t - 1]
            node_to_split.children = node_to_split.children[:t - 1]

            # Maintain linked list for leaf nodes
            new_node.next = node_to_split.next
            node_to_split.next = new_node

            parent.keys.insert(idx, new_node.keys[0])
            parent.children.insert(idx + 1, new_node)
        else:
            # For internal nodes
            new_node.keys = node_to_split.keys[t:]
            new_node.children = node_to_split.children[t:]

            mid_key = node_to_split.keys[mid_key_index]

            node_to_split.keys = node_to_split.keys[:mid_key_index]
            node_to_split.children = node_to_split.children[:t]

            parent.keys.insert(idx, mid_key)
            parent.children.insert(idx + 1, new_node)

    # Delete function
    def delete(self, k):
        self.delete_recursive(self.root, k)
        # Adjust root if necessary
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]

    def delete_recursive(self, node, k):
        idx = node.find_key(k)

        if node.leaf:
            if idx < len(node.keys) and node.keys[idx] == k:
                # Key found in leaf node
                node.keys.pop(idx)
                node.children.pop(idx)
            else:
                print(f"Key {k} not found.")
        else:
            if idx < len(node.keys) and node.keys[idx] == k:
                # Key found in internal node
                self.delete_internal_node(node, k, idx)
            else:
                child_node = node.children[idx]
                if len(child_node.keys) < self.t:
                    self.fill(node, idx)
                self.delete_recursive(node.children[idx], k)

    def delete_internal_node(self, node, k, idx):
        # Deletion from internal node
        predecessor = self.get_predecessor(node, idx)
        node.keys[idx] = predecessor
        self.delete_recursive(node.children[idx], predecessor)

    def get_predecessor(self, node, idx):
        # Find predecessor
        current = node.children[idx]
        while not current.leaf:
            current = current.children[-1]
        return current.keys[-1]

    def fill(self, node, idx):
        # Ensure that the child has at least t keys
        if idx != 0 and len(node.children[idx - 1].keys) >= self.t:
            self.borrow_from_previous(node, idx)
        elif idx != len(node.children) - 1 and len(node.children[idx + 1].keys) >= self.t:
            self.borrow_from_next(node, idx)
        else:
            if idx != len(node.children) - 1:
                self.merge(node, idx)
            else:
                self.merge(node, idx - 1)

    def borrow_from_previous(self, node, idx):
        child = node.children[idx]
        sibling = node.children[idx - 1]

        child.keys.insert(0, node.keys[idx - 1])
        if not sibling.leaf:
            child.children.insert(0, sibling.children.pop())
        else:
            child.children.insert(0, sibling.children.pop())

        node.keys[idx - 1] = sibling.keys.pop()

    def borrow_from_next(self, node, idx):
        child = node.children[idx]
        sibling = node.children[idx + 1]

        child.keys.append(node.keys[idx])
        if not sibling.leaf:
            child.children.append(sibling.children.pop(0))
        else:
            child.children.append(sibling.children.pop(0))

        node.keys[idx] = sibling.keys.pop(0)

    def merge(self, node, idx):
        child = node.children[idx]
        sibling = node.children[idx + 1]

        if not child.leaf:
            child.keys.append(node.keys.pop(idx))
            child.keys.extend(sibling.keys)
            child.children.extend(sibling.children)
        else:
            child.keys.extend(sibling.keys)
            child.children.extend(sibling.children)
            child.next = sibling.next
            node.keys.pop(idx)
        node.children.pop(idx + 1)
