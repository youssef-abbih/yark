from parser import load_structure
from typing import Optional
from pathlib import Path

def create_structure(structure: dict, root_path: Optional[Path] = None):
    root_path = Path(root_path) if root_path else Path.cwd()
    root_path = root_path.resolve()
    
    for dir_name, contents in structure.items():
        dir_path = root_path / dir_name
        try:
            dir_path.mkdir(parents=True, exist_ok=True)
        except PermissionError as e:
            raise RuntimeError(f"Permission denied while creating directory '{dir_path}': {e}")
        except FileExistsError as e:
            raise RuntimeError(f"A file already exists where a directory was expected at '{dir_path}': {e}")
        except OSError as e:
            raise RuntimeError(f"OS error while creating directory '{dir_path}': {e}")
        
        for item in contents:
            if isinstance(item, str):
                file_path = dir_path / item
                try:

                    file_path.touch(exist_ok=False)
                except PermissionError as e:
                    raise RuntimeError(f"Permission denied while creating file '{file_path}': {e}")
                except FileExistsError as e:
                    raise RuntimeError(f"File already exists at '{file_path}': {e}")
                except OSError as e:
                    raise RuntimeError(f"OS error while creating file '{file_path}': {e}")
            elif isinstance(item, dict):
                try:
                    for folder_name, folder_content in item.items():
                        create_structure({folder_name: folder_content}, dir_path)
                except RuntimeError as e:
                    raise RuntimeError(f"Error inside directory '{dir_path}': {e}")



