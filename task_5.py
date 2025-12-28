import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="#1a1a1a"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, l, y - 1, layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, r, y - 1, layer + 1)


def draw_tree(root):
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.clf()
    nx.draw(tree, pos=pos, labels=labels,
            node_color=colors, node_size=2500, arrows=False)
    plt.pause(0.8)


def build_heap_tree(heap):
    nodes = [Node(v) for v in heap]

    for i in range(len(nodes)):
        if 2 * i + 1 < len(nodes):
            nodes[i].left = nodes[2 * i + 1]
        if 2 * i + 2 < len(nodes):
            nodes[i].right = nodes[2 * i + 2]

    return nodes[0]


def generate_color(step, total):
    intensity = int(30 + (225 * step / total))
    return f"#{intensity:02x}{intensity:02x}ff"


# DFS — стек (LIFO)
def dfs_visual(root):
    stack = [root]
    visited = []
    order = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.append(node)
            order.append(node)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

    for i, node in enumerate(order):
        node.color = generate_color(i, len(order))
        draw_tree(root)


# BFS — черга (FIFO)
def bfs_visual(root):
    queue = deque([root])
    visited = []
    order = []

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            order.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    for i, node in enumerate(order):
        node.color = generate_color(i, len(order))
        draw_tree(root)


# Демонстрація
heap = [0, 4, 1, 5, 10, 3]
root = build_heap_tree(heap)

plt.figure(figsize=(8, 5))

print("DFS (обхід у глибину)")
dfs_visual(root)

print("BFS (обхід у ширину)")
bfs_visual(root)

plt.show()