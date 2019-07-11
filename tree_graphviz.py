from graphviz import Digraph

def export_bst_to_png(root, filename="tree_output"):
    dot = Digraph()
    
    def add_nodes_edges(node):
        if not node:
            return
        dot.node(str(id(node)), str(node.data))
        if node.left:
            dot.edge(str(id(node)), str(id(node.left)), label="L")
            add_nodes_edges(node.left)
        if node.right:
            dot.edge(str(id(node)), str(id(node.right)), label="R")
            add_nodes_edges(node.right)
    
    if root:
        add_nodes_edges(root)
        dot.render(filename, format='png', cleanup=True)
        print(f"Tree exported to {filename}.png")
    else:
        print("Tree kosong, tidak diekspor.")
