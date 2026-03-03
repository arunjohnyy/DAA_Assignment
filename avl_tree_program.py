# avl_tree_program.py  (for the 2nd diagram tree)
# Build the exact AVL tree shown, then Insert 70, then Delete 55.
# Save results to avl_results.txt

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(n):
    return n.height if n else 0


def update_height(n):
    n.height = 1 + max(height(n.left), height(n.right))


def balance_factor(n):
    return height(n.left) - height(n.right)


def right_rotate(y):
    x = y.left
    t2 = x.right

    x.right = y
    y.left = t2

    update_height(y)
    update_height(x)
    return x


def left_rotate(x):
    y = x.right
    t2 = y.left

    y.left = x
    x.right = t2

    update_height(x)
    update_height(y)
    return y


def rebalance(node):
    update_height(node)
    bf = balance_factor(node)

    # Left heavy
    if bf > 1:
        # LR case
        if balance_factor(node.left) < 0:
            node.left = left_rotate(node.left)
        # LL case
        return right_rotate(node)

    # Right heavy
    if bf < -1:
        # RL case
        if balance_factor(node.right) > 0:
            node.right = right_rotate(node.right)
        # RR case
        return left_rotate(node)

    return node


def insert(node, key):
    if not node:
        return Node(key)

    if key < node.key:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)

    return rebalance(node)


def min_value_node(node):
    cur = node
    while cur.left:
        cur = cur.left
    return cur


def delete(node, key):
    if not node:
        return None

    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    else:
        # 0 or 1 child
        if not node.left:
            return node.right
        if not node.right:
            return node.left

        # 2 children: replace with inorder successor
        temp = min_value_node(node.right)
        node.key = temp.key
        node.right = delete(node.right, temp.key)

    return rebalance(node)


def recompute_heights(node):
    """Used after building the exact diagram manually."""
    if not node:
        return 0
    hl = recompute_heights(node.left)
    hr = recompute_heights(node.right)
    node.height = 1 + max(hl, hr)
    return node.height


def tree_lines(node, prefix="", is_left=True, lines=None):
    """Pretty side-tree print."""
    if lines is None:
        lines = []
    if not node:
        return lines

    if node.right:
        tree_lines(node.right, prefix + ("│   " if is_left else "    "), False, lines)

    lines.append(prefix + ("└── " if is_left else "┌── ") + f"{node.key} (h={node.height})")

    if node.left:
        tree_lines(node.left, prefix + ("    " if is_left else "│   "), True, lines)

    return lines


def build_second_diagram_tree():
    r"""
    Build EXACTLY the second tree from your diagram:

                50
              /    \
            40      60
           /  \     /
         30   45   55
        /
      10
    """
    n50 = Node(50)
    n40 = Node(40)
    n60 = Node(60)
    n30 = Node(30)
    n45 = Node(45)
    n55 = Node(55)
    n10 = Node(10)

    n50.left = n40
    n50.right = n60

    n40.left = n30
    n40.right = n45

    n60.left = n55

    n30.left = n10

    recompute_heights(n50)
    return n50


# ---------------- MAIN ----------------
root = build_second_diagram_tree()

initial = tree_lines(root)

# Insert 70
root = insert(root, 70)
after_insert = tree_lines(root)

# Delete 55
root = delete(root, 55)
after_delete = tree_lines(root)

with open("avl_results.txt", "w") as f:
    f.write("Initial AVL tree (2nd diagram):\n")
    f.write("\n".join(initial))
    f.write("\n\nAfter inserting 70:\n")
    f.write("\n".join(after_insert))
    f.write("\n\nAfter deleting 55:\n")
    f.write("\n".join(after_delete))

print("✅ Done! Created avl_results.txt")
