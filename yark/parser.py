from yaml import safe_load, YAMLError

def load_structure(yaml_path) -> dict:
    """
    Load and validate the structure of a YAML file.

    Parameters:
        yaml_path (str): Path to the YAML file to load.

    Returns:
        dict: Parsed YAML content as a dictionary if valid.

    Raises:
        RuntimeError: If the file cannot be read or YAML parsing fails.
        ValueError: If the YAML content is empty, not a dictionary, or fails validation.
    """
    try:
        with open(yaml_path, 'r') as stream:
            structure = safe_load(stream)
            if not structure:
                raise ValueError("YAML file is empty or invalid.")
            if not isinstance(structure, dict):
                raise ValueError(f"Invalid YAML root type: expected a dictionary, got {type(structure).__name__}")
            _validate_structure(structure)

        return structure
    except (FileNotFoundError, YAMLError) as exc:
        raise RuntimeError(f"Failed to load YAML: {exc}")

    
def _validate_structure(structure: dict, path: str = "") -> None:
    """
    Recursively validate the folder/file structure in the YAML dictionary.

    Parameters:
        structure (dict): The YAML dictionary to validate.
        path (str): Current nested path for error messages (used internally).

    Returns:
        None: If the structure is valid.

    Raises:
        ValueError: If the structure contains invalid keys or values.
                    Keys must be folder names ending with '/'.
                    Values must be lists or dictionaries, with files as strings inside lists.
    """
    
    if not structure:
        raise ValueError("The YAML File is Empty.")
    
    for key, value in structure.items():
        if isinstance (key, str) and key.endswith('/'):
            new_path = path + key if path.endswith('/') or path == "" else path + "/" + key
            if isinstance(value, list):
                for item in value:
                    if isinstance(item, dict):
                        _validate_structure(item, new_path)
                    elif isinstance(item, str):
                        continue
                    else:
                        raise ValueError(f"Invalid item '{item}' in folder '{key}' at '{new_path}': expected a folder (dict) or filename (str), got {type(item).__name__}")

            elif isinstance(value, dict):
                _validate_structure(value, new_path)
            else:
                raise ValueError(f"Invalid value for folder '{key}' at '{new_path}': expected list or dict, got {type(value).__name__}")
        else:
            raise ValueError(f"Invalid key '{key}' at '{path}': folder keys must end with '/'")
