from typing import Optional
from pathlib import Path

def scan_existing_structure(root_path: Optional[Path] = None) -> dict:
    root_path = Path(root_path) if root_path else Path.cwd()
    root_path = root_path.resolve()
    structure = {}
    for item in root_path.iterdir():
        if item.is_dir():
            if not any(item.iterdir()):
                structure.setdefault(f"{root_path.name}/", []).append({f"{item.name}/": []})
            else:
                sub_struct = scan_existing_structure(item)
                structure.setdefault(f"{root_path.name}/", []).append(sub_struct)
        
        elif item.is_file():
            structure.setdefault(f"{root_path.name}/", []).append(item.name)
    
    return structure