class BSTNode:
    """Representasi satu simpul dalam Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    """Implementasi Binary Search Tree (BST)."""

    def __init__(self):
        self.root = None


    # =====================================
    # TUGAS 1: INSERT
    # =====================================

    def insert(self, key):
        """Menambahkan elemen baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    # =====================================
    # TUGAS 1: SEARCH
    # =====================================

    def search(self, key):
        """Mencari kunci di dalam BST."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    # =====================================
    # TUGAS 1: INORDER TRAVERSAL
    # =====================================

    def inorder_traversal(self):
        """Menghasilkan data secara ascending."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    # =====================================
    # TUGAS 2: DELETE
    # =====================================

    def _find_min_node(self, node):
        """Mencari simpul dengan nilai terkecil."""

        current = node

        while current.left is not None:
            current = current.left

        return current

    def delete(self, key):
        """Menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # Mencari posisi simpul yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:
            # Kasus 1: Tidak memiliki anak
            # Kasus 2: Hanya memiliki satu anak
            if node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # Kasus 3: Memiliki dua anak
            # Menggunakan Inorder Successor
            successor = self._find_min_node(node.right)

            node.key = successor.key

            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node

    # =====================================
    # TUGAS 3: HEIGHT
    # =====================================

    def get_height(self, node):
        """Menghitung tinggi pohon."""

        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    # =====================================
    # TUGAS 3: BALANCE FACTOR
    # =====================================

    def get_balance_factor(self, node):
        """Menghitung Balance Factor AVL."""

        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )


# =====================================
# FUNGSI ROTASI AVL
# =====================================

def right_rotate(y):
    """Melakukan Single Right Rotation."""

    x = y.left
    T3 = x.right

    # Melakukan rotasi pointer
    x.right = y
    y.left = T3

    return x


def left_rotate(x):
    """Melakukan Single Left Rotation."""

    y = x.right
    T2 = y.left

    # Melakukan rotasi pointer
    y.left = x
    x.right = T2

    return y


# =====================================
# FUNGSI MENAMPILKAN BENTUK POHON
# =====================================

def print_tree(node, indent="", label="Root"):
    """Menampilkan struktur BST di terminal."""

    if node is None:
        print(indent + label + ": -")
        return

    print(indent + label + ": " + str(node.key))

    if node.left is not None or node.right is not None:
        print_tree(node.left, indent + "   ", "L")
        print_tree(node.right, indent + "   ", "R")


# =====================================
# PROGRAM UTAMA
# =====================================

if __name__ == "__main__":

    print("=" * 50)
    print("       PRAKTIKUM 10 - STRUKTUR DATA")
    print("          BINARY SEARCH TREE")
    print("=" * 50)

    # =====================================
    # TUGAS 1: KONSTRUKSI DASAR BST
    # =====================================

    print("\nTUGAS 1: KONSTRUKSI DASAR BST")

    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for angka in data:
        bst.insert(angka)

    print("Data yang dimasukkan:", data)

    print("\nHasil Inorder Traversal:")
    print(bst.inorder_traversal())

    print("\nPengujian Search:")
    print("Pencarian 40:", bst.search(40))
    print("Pencarian 99:", bst.search(99))

    # =====================================
    # TUGAS 2: OPERASI DELETE
    # =====================================

    print("\n" + "=" * 50)
    print("TUGAS 2: OPERASI PENGHAPUSAN BST")
    print("=" * 50)

    print("\nData awal:")
    print(bst.inorder_traversal())

    # Kasus 1: Leaf Node
    print("\nKasus 1: Menghapus 20 (Leaf Node)")
    bst.delete(20)
    print("Hasil:", bst.inorder_traversal())

    # Kasus 2: Satu Anak
    print("\nKasus 2: Menghapus 30 (Satu Anak)")
    bst.delete(30)
    print("Hasil:", bst.inorder_traversal())

    # Kasus 3: Dua Anak
    print("\nKasus 3: Menghapus 70 (Dua Anak)")
    bst.delete(70)
    print("Hasil:", bst.inorder_traversal())

    # =====================================
    # TUGAS 3: EKSPERIMEN TINGGI POHON
    # =====================================

    print("\n" + "=" * 50)
    print("TUGAS 3: EKSPERIMEN TINGGI POHON")
    print("=" * 50)

    # -------------------------------------
    # EKSPERIMEN 1: BALANCED BST
    # -------------------------------------

    data_balanced = [40, 20, 60, 10, 30, 50, 70]

    tree_balanced = BinarySearchTree()

    for angka in data_balanced:
        tree_balanced.insert(angka)

    print("\n1. BALANCED BST")
    print("Data:", data_balanced)

    print("\nBentuk Pohon Balanced BST:")
    print_tree(tree_balanced.root)

    print(
        "\nTinggi Pohon:",
        tree_balanced.get_height(tree_balanced.root)
    )

    print(
        "Balance Factor Root:",
        tree_balanced.get_balance_factor(tree_balanced.root)
    )

    # -------------------------------------
    # EKSPERIMEN 2: SKEWED BST
    # -------------------------------------

    data_skewed = [10, 20, 30, 40, 50, 60, 70]

    tree_skewed = BinarySearchTree()

    for angka in data_skewed:
        tree_skewed.insert(angka)

    print("\n2. SKEWED BST")
    print("Data:", data_skewed)

    print("\nBentuk Pohon Skewed BST:")
    print_tree(tree_skewed.root)

    print(
        "\nTinggi Pohon:",
        tree_skewed.get_height(tree_skewed.root)
    )

    print(
        "Balance Factor Root:",
        tree_skewed.get_balance_factor(tree_skewed.root)
    )

    # =====================================
    # SIMULASI ROTASI AVL
    # =====================================

    print("\n" + "=" * 50)
    print("SIMULASI ROTASI AVL")
    print("=" * 50)

    print("\nSEBELUM LEFT ROTATION")

    print_tree(tree_skewed.root)

    print(
        "\nTinggi Sebelum Rotasi:",
        tree_skewed.get_height(tree_skewed.root)
    )

    print(
        "Balance Factor Sebelum Rotasi:",
        tree_skewed.get_balance_factor(tree_skewed.root)
    )

    # Melakukan Left Rotation pada root
    tree_skewed.root = left_rotate(tree_skewed.root)

    print("\nSESUDAH LEFT ROTATION")

    print_tree(tree_skewed.root)

    print(
        "\nTinggi Sesudah Rotasi:",
        tree_skewed.get_height(tree_skewed.root)
    )

    print(
        "Balance Factor Sesudah Rotasi:",
        tree_skewed.get_balance_factor(tree_skewed.root)
    )

    print("\nInorder Setelah Rotasi:")
    print(tree_skewed.inorder_traversal())

    # =====================================
    # PROGRAM SELESAI
    # =====================================

    print("\n" + "=" * 50)
    print("             PROGRAM SELESAI")
    print("=" * 50)