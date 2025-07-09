from rich.console import Console
from rich.tree import Tree

console = Console()

def render_tree(structure: dict, tree=None):
    """
    Recursively render a dict structure as a Rich tree.
    """
    if tree is None:
        root_name = list(structure.keys())[0]
        tree = Tree(f"📁 [bold blue]{root_name}[/bold blue]")
        contents = structure[root_name]
    else:
        contents = structure

    for item in contents:
        if isinstance(item, str):
            tree.add(f"📄 [green]{item}[/green]")
        elif isinstance(item, dict):
            subfolder_name = list(item.keys())[0]
            subtree = tree.add(f"📁 [bold blue]{subfolder_name}[/bold blue]")
            render_tree(item[subfolder_name], subtree)

    return tree

def print_tree(structure: dict):
    tree = render_tree(structure)
    console.print(tree)
