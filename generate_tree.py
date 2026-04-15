import os

def generate_tree(dir_path, prefix=""):
    ignores = {"venv", ".venv", "__pycache__", ".git", ".vscode", "node_modules", "instance", ".pytest_cache", "generate_tree.py", "project_tree.md", "project_tree_output.md"}
    try:
        entries = sorted(os.listdir(dir_path))
    except PermissionError:
        return ""
    entries = [e for e in entries if e not in ignores]
    tree_str = ""
    for i, entry in enumerate(entries):
        path = os.path.join(dir_path, entry)
        is_last = i == (len(entries) - 1)
        connector = "└── " if is_last else "├── "
        tree_str += f"{prefix}{connector}{entry}\n"
        if os.path.isdir(path):
            extension = "    " if is_last else "│   "
            tree_str += generate_tree(path, prefix + extension)
    return tree_str

tree_output = generate_tree(".")
with open("project_tree.md", "w", encoding="utf-8") as f:
    f.write("# Project File Tree\n\n```text\n")
    f.write(".\n")
    f.write(tree_output)
    f.write("```\n")
